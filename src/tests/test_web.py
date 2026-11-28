"""Flask-käyttöliittymän testit."""

import pytest

from src.web import create_app


@pytest.fixture
def client():
    """Luo jokaiselle testille tyhjän sovelluksen testiasiakkaan."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_etusivu_nayttaa_ohjeen_kun_varastoja_ei_ole(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Luo ensimmäinen varasto" in response.get_data(as_text=True)


def test_varaston_luonti_nayttaa_nimen_tilavuuden_ja_saldon(client):
    client.post("/varastot", data={"nimi": "Mehu", "tilavuus": "12.5"})

    response = client.get("/")
    sivu = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Mehu" in sivu
    assert "0 / 12.5 yksikköä" in sivu
    assert "Vapaana: 12.5 yksikköä" in sivu


@pytest.mark.parametrize(
    "data",
    [
        {"nimi": "", "tilavuus": "10"},
        {"nimi": "   ", "tilavuus": "10"},
        {"nimi": "Mehu", "tilavuus": "0"},
        {"nimi": "Mehu", "tilavuus": "-1"},
        {"nimi": "Mehu", "tilavuus": "ei luku"},
        {"nimi": "Mehu", "tilavuus": "inf"},
    ],
)
def test_virheellista_varastoa_ei_luoda(client, data):
    client.post("/varastot", data=data)

    response = client.get("/")
    assert "Varastoja ei ole vielä" in response.get_data(as_text=True)
    assert "Tilavuuden täytyy olla positiivinen luku" in response.get_data(as_text=True) or (
        "Anna varastolle nimi" in response.get_data(as_text=True)
    )


def test_lisays_muodostaa_saldon_ja_tayttaa_varaston_kapasiteetin_mukaan(client):
    client.post("/varastot", data={"nimi": "Mehu", "tilavuus": "10"})

    client.post("/varastot/0/lisaa", data={"maara": "7"})
    response = client.get("/")
    assert "Saldo: 7 / 10 yksikköä" in response.get_data(as_text=True)

    client.post("/varastot/0/lisaa", data={"maara": "8"})
    response = client.get("/")
    assert "Saldo: 10 / 10 yksikköä" in response.get_data(as_text=True)
    assert "Varastoon mahtui vain 3 yksikköä" in response.get_data(as_text=True)


def test_otto_palauttaa_toteutuneen_maaran_eika_saldo_mene_negatiiviseksi(client):
    client.post("/varastot", data={"nimi": "Mehu", "tilavuus": "10"})
    client.post("/varastot/0/lisaa", data={"maara": "4"})

    client.post("/varastot/0/ota", data={"maara": "7"})

    response = client.get("/")
    assert "Saldo: 0 / 10 yksikköä" in response.get_data(as_text=True)
    assert "Varastossa oli vain 4 yksikköä" in response.get_data(as_text=True)


def test_otto_nayttaa_palautteen_kun_koko_maara_on_saatavilla(client):
    client.post("/varastot", data={"nimi": "Mehu", "tilavuus": "10"})
    client.post("/varastot/0/lisaa", data={"maara": "4"})

    client.post("/varastot/0/ota", data={"maara": "4"})

    response = client.get("/")
    assert "Saldo: 0 / 10 yksikköä" in response.get_data(as_text=True)
    assert "Varastosta otettiin 4 yksikköä" in response.get_data(as_text=True)


@pytest.mark.parametrize("toiminto", ["lisaa", "ota"])
@pytest.mark.parametrize("maara", ["", "0", "-2", "virhe", "nan", "inf"])
def test_virheellinen_tavaramaara_ei_muuta_saldoa(client, toiminto, maara):
    client.post("/varastot", data={"nimi": "Mehu", "tilavuus": "10"})
    client.post("/varastot/0/lisaa", data={"maara": "5"})

    client.post(f"/varastot/0/{toiminto}", data={"maara": maara})

    response = client.get("/")
    assert "Saldo: 5 / 10 yksikköä" in response.get_data(as_text=True)
    assert "Anna positiivinen, kelvollinen määrä" in response.get_data(as_text=True)


def test_varaston_ja_toiminnon_taytyy_olla_olemassa(client):
    assert client.post("/varastot/0/lisaa", data={"maara": "1"}).status_code == 404
    assert client.post("/varastot/0/poista", data={"maara": "1"}).status_code == 404
