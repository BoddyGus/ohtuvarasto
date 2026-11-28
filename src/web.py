"""Flask-web-käyttöliittymä Ohtuvarastolle."""

import math
import os
import secrets

from flask import (
    Blueprint,
    Flask,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from .varasto import Varasto

web = Blueprint("web", __name__)


def _lue_luku(arvo):
    """Palauttaa äärellisen liukuluvun tai None virheelliselle syötteelle."""
    try:
        luku = float(arvo)
    except (TypeError, ValueError):
        return None

    return luku if math.isfinite(luku) else None


@web.get("/")
def index():
    return render_template(
        "index.html", varastot=current_app.config["VARASTOT"]
    )


@web.post("/varastot")
def luo_varasto():
    nimi = request.form.get("nimi", "").strip()
    tilavuus = _lue_luku(request.form.get("tilavuus"))
    if not nimi:
        flash("Anna varastolle nimi.", "virhe")
    elif tilavuus is None or tilavuus <= 0:
        flash("Tilavuuden täytyy olla positiivinen luku.", "virhe")
    else:
        current_app.config["VARASTOT"].append(
            {"nimi": nimi, "varasto": Varasto(tilavuus)}
        )
        flash(f"Varasto {nimi} luotiin.", "onnistui")
    return redirect(url_for("web.index"))


def _ilmoita_lisayksesta(varasto, maara):
    ennen = varasto.saldo
    varasto.lisaa_varastoon(maara)
    toteutunut = varasto.saldo - ennen
    if toteutunut < maara:
        flash(f"Varastoon mahtui vain {toteutunut:g} yksikköä.", "huomio")
    else:
        flash(f"Varastoon lisättiin {toteutunut:g} yksikköä.", "onnistui")


def _ilmoita_otosta(varasto, maara):
    toteutunut = varasto.ota_varastosta(maara)
    if toteutunut < maara:
        flash(f"Varastossa oli vain {toteutunut:g} yksikköä.", "huomio")
    else:
        flash(f"Varastosta otettiin {toteutunut:g} yksikköä.", "onnistui")


def _ilmoita_muutoksesta(varasto, toiminto, maara):
    if toiminto == "lisaa":
        _ilmoita_lisayksesta(varasto, maara)
    else:
        _ilmoita_otosta(varasto, maara)


@web.post("/varastot/<int:varasto_id>/<toiminto>")
def muuta_saldoa(varasto_id, toiminto):
    varastot = current_app.config["VARASTOT"]
    if varasto_id >= len(varastot) or toiminto not in ("lisaa", "ota"):
        return "Varastoa ei löytynyt.", 404

    maara = _lue_luku(request.form.get("maara"))
    if maara is None or maara <= 0:
        flash("Anna positiivinen, kelvollinen määrä.", "virhe")
    else:
        _ilmoita_muutoksesta(varastot[varasto_id]["varasto"], toiminto, maara)
    return redirect(url_for("web.index"))


def create_app():
    """Luo sovelluksen ja sen muistissa säilytettävän varastolistan."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = (
        os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    )
    app.config["VARASTOT"] = []
    app.register_blueprint(web)
    return app
