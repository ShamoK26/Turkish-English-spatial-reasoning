"""Otomatik puanlama. Kural (tam çalıştırmadan önce sabitlenir):
1. Harfler küçültülür, Türkçe karakterler sadeleştirilir (İ/I/ı -> i, ğ -> g, ü -> u).
2. 'kuzey doğu', 'north-east' gibi ayrı yazımlar birleştirilir.
3. Yalnızca TAM KELİME eşleşmesi sayılır; 'kuzeybatı' içindeki 'kuzey' sayılmaz.
4. Cevapta tam olarak bir farklı yön varsa o alınır; hiç yoksa ya da birden fazlaysa geçersizdir.
5. Yön, sorunun dilinde yazılmış olmalıdır. Geçersiz cevap toplamda kalır ve yanlış sayılır.
Kullanım: python src/score.py results/raw/*.jsonl"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict

from spatial import LABELS

CONDITIONS = ["tr_clean", "tr_irrelevant", "en_clean", "en_irrelevant"]


def fold(s):
    return s.replace("İ", "i").replace("I", "i").lower().translate(str.maketrans("ığüöşç", "iguosc"))


def parse(text, lang):
    """Cevaptaki yönün kodunu verir; geçersizse None."""
    t = fold(text or "")
    if lang == "tr":
        t = re.sub(r"\b(kuzey|guney)[\s-]+(dogu|bati)", r"\1\2", t)
        # kuzeyinde, doğusundadır, batıdadır, güneydir gibi ekli biçimler
        t = re.sub(r"\b((?:kuzey|guney)?(?:dogu|bati)|kuzey|guney)"
                   r"(?:s?[iu]nd[ae](?:d[iu]r)?|d[ae](?:d[iu]r)?|d[iu]r)\b", r"\1", t)
    else:
        t = re.sub(r"\b(north|south)[\s-]+(east|west)\b", r"\1\2", t)
    names = {fold(v): k for k, v in LABELS[lang].items()}
    found = {names[w] for w in re.findall(r"\w+", t) if w in names}
    return found.pop() if len(found) == 1 else None


def main(files, cases_path="data/pilot.jsonl"):
    cases = {c["id"]: c for c in map(json.loads, open(cases_path, encoding="utf-8"))}
    rows, by = [], defaultdict(dict)
    for path in files:
        for r in map(json.loads, open(path, encoding="utf-8")):
            got = parse(r["response"], r["condition"][:2])
            gold = cases[r["id"]]["answer"]
            rows.append({"model": r["model"], "id": r["id"], "condition": r["condition"],
                         "hops": cases[r["id"]]["hops"], "gold": gold,
                         "parsed": got or "INVALID", "correct": int(got == gold)})
            by[r["model"], r["condition"]][r["id"]] = rows[-1]
    with open("results/scored.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rows[0].keys())
        w.writeheader()
        w.writerows(rows)

    labels = Counter(c["answer"] for c in cases.values())
    out = [f"Doğru cevap dağılımı: {dict(labels)}. "
           f"En sık etiketi hep seçmenin doğruluğu: {max(labels.values()) / len(cases):.1%}\n",
           "| Model | Koşul | Doğru / toplam | Doğruluk | Geçersiz |", "|---|---|---|---|---|"]
    models = sorted({m for m, _ in by})
    for m in models:
        for c in CONDITIONS:
            # Eksik satırlar da geçersiz ve yanlış sayılır, toplam hep aynıdır
            ok = sum(r["correct"] for r in by[m, c].values())
            bad = len(cases) - sum(r["parsed"] != "INVALID" for r in by[m, c].values())
            out.append(f"| {m} | {c} | {ok}/{len(cases)} | {ok / len(cases):.1%} | {bad} |")
    out += ["", "| Model | Karşılaştırma | Doğrudan yanlışa | Yanlıştan doğruya |", "|---|---|---|---|"]
    for m in models:
        for a, b in (("tr_clean", "tr_irrelevant"), ("en_clean", "en_irrelevant"), ("en_clean", "tr_clean")):
            hit = lambda c, i: by[m, c].get(i, {}).get("correct", 0)
            lost = [i for i in cases if hit(a, i) and not hit(b, i)]
            won = [i for i in cases if hit(b, i) and not hit(a, i)]
            out.append(f"| {m} | {a} → {b} | {', '.join(lost) or '-'} | {', '.join(won) or '-'} |")
    text = "\n".join(out) + "\n"
    open("results/summary.md", "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    args = sys.argv[1:]
    path = "data/pilot.jsonl"
    if args and args[0] == "--cases":
        path, args = args[1], args[2:]
    main(args, path)
