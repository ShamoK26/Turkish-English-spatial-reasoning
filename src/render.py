"""Aynı yapısal durumu Türkçe ve İngilizce soruya çevirir."""
from spatial import LABELS

VOWELS = "aıoueiöü"
NAMES = ["Mert", "Elif", "Can", "Zeynep", "Ece", "Deniz", "Burcu", "Ali",
         "Derya", "Kerem", "Ada", "Bora", "Ceren", "Umut"]
LOC_TR = {"N": "kuzeyindedir", "S": "güneyindedir", "E": "doğusundadır", "W": "batısındadır",
          "NE": "kuzeydoğusundadır", "NW": "kuzeybatısındadır",
          "SE": "güneydoğusundadır", "SW": "güneybatısındadır"}


def _last_vowel(name):
    return [c for c in name.replace("I", "ı").replace("İ", "i").lower() if c in VOWELS][-1]


def genitive(name):  # Mert'in, Can'ın, Umut'un, Ece'nin
    v = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[_last_vowel(name)]
    return f"{name}'{'n' if name[-1] in VOWELS else ''}{v}n"


def dative(name):  # Mert'e, Can'a, Ece'ye
    v = "a" if _last_vowel(name) in "aıou" else "e"
    return f"{name}'{'y' if name[-1] in VOWELS else ''}{v}"


def sentence(rel, lang):
    a, d, b = rel
    if lang == "tr":
        return f"{a}, {genitive(b)} bir kare {LOC_TR[d]}."
    return f"{a} is one square {LABELS['en'][d]} of {b}."


def render(relations, target, reference, lang):
    story = " ".join(sentence(r, lang) for r in relations)
    options = ", ".join(LABELS[lang].values())
    if lang == "tr":
        return (f"{story} {target}, {dative(reference)} göre hangi yöndedir? "
                f"Yalnızca yönün adını yaz. Seçenekler: {options}.")
    return (f"{story} In which direction is {target} from {reference}? "
            f"Write only the direction. Options: {options}.")
