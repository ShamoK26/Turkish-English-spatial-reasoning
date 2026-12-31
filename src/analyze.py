"""Hata analizi: ilişki sayısına göre doğruluk, hata türleri, eşleştirilmiş test, grafik.
Önce score.py çalıştırılmalıdır. Kullanım: python src/analyze.py --cases data/full.jsonl"""
import argparse
import csv
import json
from collections import Counter
from math import comb

from score import CONDITIONS
from spatial import MOVES

COMPASS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
KINDS = {1: "45° (komşu yön)", 2: "90°", 3: "135°", 4: "180° (ters yön)"}


def angle(a, b):
    d = abs(COMPASS.index(a) - COMPASS.index(b))
    return min(d, 8 - d)


def sign_test(lost, won):
    """İki yönlü tam McNemar testi: yalnızca değişen durumlara bakar."""
    n, k = lost + won, min(lost, won)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def svg(acc, models, path):
    """Ek paket gerektirmeyen çubuk grafik."""
    colors = {"tr_clean": "#1f5fa8", "tr_irrelevant": "#8fb8e0", "en_clean": "#b4531a", "en_irrelevant": "#efb48c"}
    names = {"tr_clean": "Türkçe", "tr_irrelevant": "Türkçe + ilgisiz",
             "en_clean": "İngilizce", "en_irrelevant": "İngilizce + ilgisiz"}
    top, h, left, gw = 60, 240, 55, 300
    width = left + gw * len(models) + 20
    y = lambda v: top + h * (1 - v / 0.6)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 350" font-family="sans-serif" font-size="13">',
         f'<rect width="{width}" height="350" fill="white"/>']
    for i, c in enumerate(CONDITIONS):
        x = left + i * 150
        s.append(f'<rect x="{x}" y="14" width="12" height="12" fill="{colors[c]}"/><text x="{x + 17}" y="25">{names[c]}</text>')
    for t in range(0, 61, 10):
        s.append(f'<line x1="{left}" x2="{width - 20}" y1="{y(t / 100)}" y2="{y(t / 100)}" stroke="#ddd"/>'
                 f'<text x="{left - 8}" y="{y(t / 100) + 4}" text-anchor="end">%{t}</text>')
    for m, name in enumerate(models):
        x0 = left + m * gw + 40
        for i, c in enumerate(CONDITIONS):
            v = acc[name, c]
            s.append(f'<rect x="{x0 + i * 56}" y="{y(v)}" width="50" height="{y(0) - y(v)}" fill="{colors[c]}"/>'
                     f'<text x="{x0 + i * 56 + 25}" y="{y(v) - 5}" text-anchor="middle">%{v * 100:.1f}</text>'.replace(f"{v * 100:.1f}", f"{v * 100:.1f}".replace(".", ",")))
        s.append(f'<text x="{x0 + 109}" y="{y(0) + 20}" text-anchor="middle">{name}</text>')
    s.append(f'<line x1="{left}" x2="{width - 20}" y1="{y(.125)}" y2="{y(.125)}" stroke="#333" stroke-dasharray="5 4"/>'
             f'<text x="{left}" y="338" fill="#333">Kesikli çizgi: rastgele tahmin (%12,5)</text></svg>')
    open(path, "w", encoding="utf-8").write("\n".join(s))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cases", default="data/full.jsonl")
    cases = {c["id"]: c for c in map(json.loads, open(p.parse_args().cases, encoding="utf-8"))}
    rows = list(csv.DictReader(open("results/scored.csv", encoding="utf-8")))
    models = sorted({r["model"] for r in rows})
    get = {(r["model"], r["condition"], r["id"]): r for r in rows}
    ok = lambda m, c, i: int(get[m, c, i]["correct"])
    out, acc = [], {}

    out += ["### İlişki sayısına göre doğruluk\n", "| Model | Koşul | 2 ilişki | 3 ilişki | 4 ilişki |", "|---|---|---|---|---|"]
    for m in models:
        for c in CONDITIONS:
            acc[m, c] = sum(ok(m, c, i) for i in cases) / len(cases)
            cell = []
            for h in (2, 3, 4):
                ids = [i for i in cases if cases[i]["hops"] == h]
                cell.append(f"{sum(ok(m, c, i) for i in ids)}/{len(ids)}")
            out.append(f"| {m} | {c} | " + " | ".join(cell) + " |")

    out += ["\n### Doğru cevabın türüne göre doğruluk\n",
            "| Model | Koşul | Düz yön (kuzey, güney, doğu, batı) | Çapraz yön |", "|---|---|---|---|"]
    for m in models:
        for c in CONDITIONS:
            cell = []
            for size in (1, 2):
                ids = [i for i in cases if len(cases[i]["answer"]) == size]
                cell.append(f"{sum(ok(m, c, i) for i in ids)}/{len(ids)}")
            out.append(f"| {m} | {c} | " + " | ".join(cell) + " |")

    out += ["\n### Son gerekli cümledeki yönü tekrarlama\n",
            "Bu davranış 56 sorunun yalnızca "
            f"{sum(c['relations'][-1][1] == c['answer'] for c in cases.values())} tanesinde doğru cevabı verir.\n",
            "| Model | Koşul | Cevabı son gerekli cümledeki yönle aynı olan soru |", "|---|---|---|"]
    for m in models:
        for c in CONDITIONS:
            n = sum(get[m, c, i]["parsed"] == cases[i]["relations"][-1][1] for i in cases)
            out.append(f"| {m} | {c} | {n}/{len(cases)} |")

    out += ["\n### Eşleştirilmiş karşılaştırma\n",
            "| Model | Karşılaştırma | Doğru → yanlış | Yanlış → doğru | p (McNemar, tam) |", "|---|---|---|---|---|"]
    for m in models:
        for a, b in (("tr_clean", "tr_irrelevant"), ("en_clean", "en_irrelevant"),
                     ("en_clean", "tr_clean"), ("en_irrelevant", "tr_irrelevant")):
            lost = sum(ok(m, a, i) > ok(m, b, i) for i in cases)
            won = sum(ok(m, a, i) < ok(m, b, i) for i in cases)
            out.append(f"| {m} | {a} → {b} | {lost} | {won} | {sign_test(lost, won):.3f} |")

    out += ["\n### Hata türleri (doğru yönle verilen yön arasındaki açı)\n",
            "| Model | Koşul | " + " | ".join(KINDS.values()) + " | Geçersiz | Hata toplamı |", "|---|---|" + "---|" * 6]
    for m in models:
        for c in CONDITIONS:
            k = Counter()
            for i in cases:
                r = get[m, c, i]
                if not ok(m, c, i):
                    k["x" if r["parsed"] == "INVALID" else angle(r["gold"], r["parsed"])] += 1
            out.append(f"| {m} | {c} | " + " | ".join(str(k[a]) for a in KINDS) + f" | {k['x']} | {sum(k.values())} |")

    out += ["\n### Modelin verdiği yönlerin dağılımı (doğrusu her yön için 7)\n",
            "| Model | Koşul | " + " | ".join(MOVES) + " |", "|---|---|" + "---|" * 8]
    for m in models:
        for c in CONDITIONS:
            k = Counter(get[m, c, i]["parsed"] for i in cases)
            out.append(f"| {m} | {c} | " + " | ".join(str(k[d]) for d in MOVES) + " |")
    text = "\n".join(out) + "\n"
    open("results/error_analysis.md", "w", encoding="utf-8").write(text)
    svg(acc, models, "results/accuracy.svg")
    print(text)


if __name__ == "__main__":
    main()
