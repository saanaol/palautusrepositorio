from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def _alusta_peli(self):
        self._tekoaly = self._luo_tekoaly()

    def _luo_tekoaly(self):
        return Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")

        return siirto

    def _aseta_siirto(self, siirto):
        self._tekoaly.aseta_siirto(siirto)
