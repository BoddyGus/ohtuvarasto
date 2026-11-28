import unittest
from src.varasto import Varasto


class TestVarasto(unittest.TestCase):
    def setUp(self):
        self.varasto = Varasto(10)

    def test_konstruktori_luo_tyhjan_varaston(self):
        # https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertAlmostEqual
        self.assertAlmostEqual(self.varasto.saldo, 0)

    def test_uudella_varastolla_oikea_tilavuus(self):
        self.assertAlmostEqual(self.varasto.tilavuus, 10)

    def test_lisays_lisaa_saldoa(self):
        self.varasto.lisaa_varastoon(8)

        self.assertAlmostEqual(self.varasto.saldo, 8)

    def test_lisays_lisaa_pienentaa_vapaata_tilaa(self):
        self.varasto.lisaa_varastoon(8)

        # vapaata tilaa pitäisi vielä olla tilavuus-lisättävä määrä eli 2
        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 2)

    def test_ottaminen_palauttaa_oikean_maaran(self):
        self.varasto.lisaa_varastoon(8)

        saatu_maara = self.varasto.ota_varastosta(2)

        self.assertAlmostEqual(saatu_maara, 2)

    def test_ottaminen_lisaa_tilaa(self):
        self.varasto.lisaa_varastoon(8)

        self.varasto.ota_varastosta(2)

        # varastossa pitäisi olla tilaa 10 - 8 + 2 eli 4
        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 4)

    def test_negatiivinen_alkusaldo_nollataan(self):
        varasto = Varasto(10, -1)
        self.assertEqual(varasto.saldo, 0)

    def test_liian_suuri_alkusaldo_tayttaa_varaston(self):
        varasto = Varasto(10, 20)
        self.assertEqual(varasto.saldo, 10)

    def test_negatiivista_maaraa_ei_lisata(self):
        self.varasto.lisaa_varastoon(-1)
        self.assertEqual(self.varasto.saldo, 0)

    def test_liian_suuri_lisays_tayttaa_varaston(self):
        self.varasto.lisaa_varastoon(20)
        self.assertEqual(self.varasto.saldo, 10)

    def test_negatiivista_maaraa_ei_voi_ottaa(self):
        self.assertEqual(self.varasto.ota_varastosta(-1), 0)
        self.assertEqual(self.varasto.saldo, 0)

    def test_varastoa_enempaa_ei_voi_ottaa(self):
        self.varasto.lisaa_varastoon(5)
        saatu_maara = self.varasto.ota_varastosta(10)

        self.assertEqual(saatu_maara, 5)
        self.assertEqual(self.varasto.saldo, 0)

    def test_str_palauttaa_oikean_merkkijonon(self):
        self.assertEqual(
            str(self.varasto),
            "saldo = 0, vielä tilaa 10"
        )
    def test_tilavuus_nolla(self):
        varasto = Varasto(0)
        self.assertEqual(varasto.tilavuus, 0)
        self.assertEqual(varasto.saldo, 0)

    def test_alkusaldo_yhtakuin_tilavuus(self):
        varasto = Varasto(10, 10)
        self.assertEqual(varasto.saldo, 10)

    def test_lisays_yhtakuin_vapaa_tila(self):
        self.varasto.lisaa_varastoon(10)
        self.assertEqual(self.varasto.saldo, 10)

    def test_nollamaaraa_lisattaessa_saldo_ei_muutu(self):
        self.varasto.lisaa_varastoon(0)
        self.assertEqual(self.varasto.saldo, 0)

    def test_nollamaaraa_otettaessa_saldo_ei_muutu(self):
        saatu_maara = self.varasto.ota_varastosta(0)
        self.assertEqual(saatu_maara, 0)
        self.assertEqual(self.varasto.saldo, 0)

    def test_koko_saldo_otetaan(self):
        self.varasto.lisaa_varastoon(10)
        saatu_maara = self.varasto.ota_varastosta(10)

        self.assertEqual(saatu_maara, 10)
        self.assertEqual(self.varasto.saldo, 0)

    def test_str_taydesta_varastosta(self):
        self.varasto.lisaa_varastoon(10)
        self.assertEqual(
            str(self.varasto),
            "saldo = 10, vielä tilaa 0"
        )
