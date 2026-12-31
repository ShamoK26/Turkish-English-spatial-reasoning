"""Temel durumları üretir ve her birini dört koşulda yazar.
Kullanım: python src/generate.py --n 8 --seed 401 --out data/pilot.jsonl"""
import argparse
import json
import random
from collections import Counter

from render import NAMES, render
from spatial import MOVES, solve

DIRS = list(MOVES)
N_DISTRACTORS = 2


def make_case(i, rng, prefix):
    want = DIRS[i % 8]                  # 8 yön eşit sayıda
    hops = 2 + (i + i // 8) % 3         # 2, 3 veya 4 ilişki
    names = rng.sample(NAMES, hops + 1 + N_DISTRACTORS + 1)
    chain, extra = names[:hops + 1], names[hops + 1:]
    while True:                         # istenen cevabı veren geçerli dizilimi ara
        rels = [(chain[k + 1], rng.choice(DIRS), chain[k]) for k in range(hops)]
        try:
            if solve(rels, chain[-1], chain[0]) == want:
                break
        except ValueError:
            pass
    # İlgisiz ilişkiler: sorulan kişilerle hiç bağlantısı olmayan ayrı bir grup
    while True:
        noise = [(extra[k + 1], rng.choice(DIRS), extra[k]) for k in range(N_DISTRACTORS)]
        try:
            solve(noise, extra[-1], extra[0])
            break
        except ValueError:
            pass
    mixed = list(rels)
    for r in noise:
        mixed.insert(rng.randint(0, len(mixed)), r)
    target, ref = chain[-1], chain[0]
    assert solve(mixed, target, ref) == want
    return {
        "id": f"{prefix}-{i + 1:03d}", "hops": hops, "relations": rels,
        "relations_with_irrelevant": mixed, "target": target, "reference": ref, "answer": want,
        "prompts": {f"{lang}_{cond}": render(r, target, ref, lang)
                    for lang in ("tr", "en")
                    for cond, r in (("clean", rels), ("irrelevant", mixed))},
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=8)
    p.add_argument("--seed", type=int, default=401)
    p.add_argument("--prefix", default="pilot")
    p.add_argument("--out", default="data/pilot.jsonl")
    a = p.parse_args()
    rng = random.Random(a.seed)
    cases = [make_case(i, rng, a.prefix) for i in range(a.n)]
    with open(a.out, "w", encoding="utf-8") as f:
        for c in cases:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(len(cases), "temel durum;", "cevap dağılımı:", dict(Counter(c["answer"] for c in cases)))


if __name__ == "__main__":
    main()
