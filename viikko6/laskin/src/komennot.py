class Laskukomento:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = None

    def _lue_arvo(self):
        try:
            return int(self._lue_syote())
        except (TypeError, ValueError):
            return 0

    def _tallenna_arvo(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()

    def kumoa(self):
        if self._edellinen_arvo is None:
            return

        self._sovelluslogiikka.nollaa()
        self._sovelluslogiikka.plus(self._edellinen_arvo)
        self._edellinen_arvo = None


class Summa(Laskukomento):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.plus(self._lue_arvo())


class Erotus(Laskukomento):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.miinus(self._lue_arvo())


class Nollaus(Laskukomento):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.nollaa()
