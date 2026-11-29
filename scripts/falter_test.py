"""Tests fuer die Artzuordnung: python scripts/falter_test.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schmetterlinge_holen import KORREKTUREN, art_bestimmen, binomen  # noqa: E402

assert binomen("Aglais io (Linnaeus, 1758)") == "Aglais io"
assert binomen("Coenonympha Hübner, 1819") == ""
assert binomen("Erebia spec Hoffmann, 1950") == "" and binomen("Aricia fm") == "" and binomen("Colias sp.") == ""
assert art_bestimmen({"speciesKey": 1, "species": "Aglais io"}) == (1, "Aglais io")
APOLLO = ("korr:Parnassius sacerdos", "Parnassius sacerdos")
assert art_bestimmen({"speciesKey": 2, "species": "Parnassius corybas",
                      "scientificName": "Parnassius phoebus sacerdos Stichel, 1906"}) == APOLLO
assert art_bestimmen({"speciesKey": 3, "species": "Parnassius phoebus"}) == APOLLO
assert art_bestimmen({"speciesKey": 4, "species": "Parnassius apollo"}) == (4, "Parnassius apollo")
assert art_bestimmen({"speciesKey": None, "species": ""}) is None


def art(gemeldet, sci, species, key=0, sk=99):
    r = art_bestimmen({"key": key, "speciesKey": sk if species else None, "species": species,
                       "scientificName": sci, "verbatimScientificName": gemeldet})
    return r and r[1]


WALDPORTIER = ("Brintesia circe (Fabricius, 1775)", "Loweia tityrus")
assert art("Brintesia circe", *WALDPORTIER) == "Brintesia circe"
assert art("Lycaena tityrus", "Lycaena tityrus (Poda, 1761)", "Loweia tityrus") == "Loweia tityrus"
assert art("Brintesia circe", *WALDPORTIER, key=KORREKTUREN["ausnahmen"][0]) == "Loweia tityrus"
assert art("Coenonympha gardetta", "Coenonympha Hübner, 1819", "") == "Coenonympha gardetta"
assert art("Coenonympha arcania", "Coenonympha arcania (L.)", "Coenonympha arcania") == "Coenonympha arcania"
assert art("Erebia styx Freyer, 1834", "Erebia styx Bang-Haas, 1927", "Callerebia mani") == "Erebia styx"
assert art("Callerebia mani", "Callerebia mani (de Nicéville, 1880)", "Callerebia mani") == "Callerebia mani"
assert art("Erebia spec.", "Erebia spec Hoffmann, 1950", "Erebia arete") is None
assert art("Erebia claudina", "Erebia claudina Borkhausen, 1788", "Erebia arete") == "Erebia claudina"
assert art("Erebia stirius/styx Agg.", "Erebia stirius Godart, 1823", "Erebia parmenio") is None
assert art("Erebia spec.", "Erebia Dalman, 1816", "") is None
for liste in ("namen", "zweifelhaft"):
    for n in KORREKTUREN[liste]:
        assert binomen(n) == n, n
# Ziele duerfen nicht selbst weiter umgebogen werden (sonst haengt es von der Reihenfolge ab)
for ziel in KORREKTUREN["arten"].values():
    assert KORREKTUREN["arten"].get(ziel, ziel) == ziel, ziel
print("Artzuordnung ok")
