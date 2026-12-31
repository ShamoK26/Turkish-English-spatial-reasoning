"""python -m unittest discover tests"""
import random
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from generate import make_case
from render import LOC_TR, dative, genitive
from score import parse
from spatial import LABELS, solve


def read_back(prompt, lang):
    """Cümleleri tekrar yapıya çevirir: iki dilin aynı bilgiyi verdiğini bağımsız denetler."""
    if lang == "tr":
        inv = {v: k for k, v in LOC_TR.items()}
        rels = [(a, inv[d], b) for a, b, d in re.findall(r"(\w+), (\w+)'\w+ bir kare (\w+)\.", prompt)]
        q = re.search(r"(\w+), (\w+)'\w+ göre", prompt).groups()
    else:
        inv = {v: k for k, v in LABELS["en"].items()}
        rels = [(a, inv[d], b) for a, d, b in re.findall(r"(\w+) is one square (\w+) of (\w+)\.", prompt)]
        q = re.search(r"is (\w+) from (\w+)\?", prompt).groups()
    return rels, q


class Tests(unittest.TestCase):
    def test_site_examples(self):
        r = [("Elif", "N", "Mert"), ("Can", "E", "Elif"), ("Zeynep", "S", "Can")]
        self.assertEqual(solve(r, "Zeynep", "Mert"), "E")
        self.assertEqual(solve([("B", "W", "G"), ("J", "S", "B")], "G", "J"), "NE")
        self.assertEqual(solve([("Ada", "W", "Bora"), ("Ceren", "S", "Bora")], "Ada", "Ceren"), "NW")

    def test_invalid_cases_rejected(self):
        for r, t in (([("B", "N", "A"), ("C", "S", "B")], "C"),                    # üst üste
                     ([("B", "N", "A"), ("C", "N", "B"), ("D", "E", "C")], "D"),   # tam çapraz değil
                     ([("B", "N", "A"), ("D", "E", "C")], "D")):                   # bağlantı yok
            with self.assertRaises(ValueError):
                solve(r, t, "A")

    def test_suffixes(self):
        self.assertEqual([genitive(n) for n in ("Mert", "Can", "Umut", "Ece", "Bora", "Burcu")],
                         ["Mert'in", "Can'ın", "Umut'un", "Ece'nin", "Bora'nın", "Burcu'nun"])
        self.assertEqual([dative(n) for n in ("Mert", "Can", "Ece", "Ada")],
                         ["Mert'e", "Can'a", "Ece'ye", "Ada'ya"])

    def test_versions_equivalent(self):
        rng = random.Random(1)
        for i in range(56):
            c = make_case(i, rng, "t")
            for cond, key in (("clean", "relations"), ("irrelevant", "relations_with_irrelevant")):
                for lang in ("tr", "en"):
                    rels, (t, ref) = read_back(c["prompts"][f"{lang}_{cond}"], lang)
                    self.assertEqual(rels, c[key])
                    self.assertEqual(solve(rels, t, ref), c["answer"])

    def test_scoring(self):
        for text, lang, want in (
                ("Kuzeybatı", "tr", "NW"), ("KUZEYBATI.", "tr", "NW"), ("**doğu**", "tr", "E"),
                ("kuzey doğu", "tr", "NE"), ("Mert'in güneybatısındadır.", "tr", "SW"),
                ("batıdadır", "tr", "W"), ("Ada, Burcu'ya göre güneydir.", "tr", "S"), ("kuzey veya batı", "tr", None), ("east", "tr", None),
                ("Northwest", "en", "NW"), ("north-east", "en", "NE"), ("South West", "en", "SW"),
                ("north or east", "en", None), ("", "en", None), (None, "tr", None)):
            self.assertEqual(parse(text, lang), want, text)


if __name__ == "__main__":
    unittest.main()
