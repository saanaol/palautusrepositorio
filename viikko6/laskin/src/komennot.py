class Laskukomento:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote

    def _lue_arvo(self):
        try:
            return int(self._lue_syote())
        except (TypeError, ValueError):
            return 0


class Summa(Laskukomento):
    def suorita(self):
        self._sovelluslogiikka.plus(self._lue_arvo())


class Erotus(Laskukomento):
    def suorita(self):
        self._sovelluslogiikka.miinus(self._lue_arvo())


class Nollaus(Laskukomento):
    def suorita(self):
        self._sovelluslogiikka.nollaa()


class Kumoa(Laskukomento):
    def suorita(self):
        pass
