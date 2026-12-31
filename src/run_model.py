"""Her durumu her koşulda modele sorar, ham cevabı değiştirmeden kaydeder.
OpenAI uyumlu her sunucuyla çalışır (Ollama varsayılan adresi kullanılıyor).
Kullanım: python src/run_model.py --model MODEL_ADI --cases data/pilot.jsonl --out results/raw/MODEL.jsonl"""
import argparse
import json
import os
import urllib.request
from datetime import datetime, timezone

SETTINGS = {"temperature": 0, "seed": 401, "max_tokens": 64}


def ask(url, model, prompt):
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], **SETTINGS}
    headers = {"Content-Type": "application/json"}
    if os.environ.get("LLM_API_KEY"):   # anahtarı asla koda veya GitHub'a yazma
        headers["Authorization"] = "Bearer " + os.environ["LLM_API_KEY"]
    req = urllib.request.Request(url + "/chat/completions", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--cases", default="data/pilot.jsonl")
    p.add_argument("--out", required=True)
    p.add_argument("--base-url", default="http://localhost:11434/v1")
    p.add_argument("--resume", action="store_true",
                   help="yalnızca bağlantı hatası yüzünden cevapsız kalan soruları yeniden sorar")
    a = p.parse_args()
    done = {}
    if a.resume:                            # alınmış hiçbir cevap yeniden sorulmaz
        for line in open(a.out, encoding="utf-8"):
            r = json.loads(line)
            if r["error"] is None:
                done[r["id"], r["condition"]] = line
    cases = [json.loads(line) for line in open(a.cases, encoding="utf-8")]
    # Sunucu hiç açık değilse yüzlerce boş satır yazmak yerine baştan dur
    urllib.request.urlopen(a.base_url + "/models", timeout=30).close()
    with open(a.out, "w", encoding="utf-8") as f:
        for c in cases:
            for cond, prompt in c["prompts"].items():
                if (c["id"], cond) in done:
                    f.write(done[c["id"], cond])
                    continue
                error, text = None, None
                try:
                    text = ask(a.base_url, a.model, prompt)
                except Exception as e:      # cevap gelmezse de satır kalır, yanlış sayılır
                    error = repr(e)
                f.write(json.dumps({
                    "id": c["id"], "condition": cond, "model": a.model, "settings": SETTINGS,
                    "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "prompt": prompt, "response": text, "error": error}, ensure_ascii=False) + "\n")
                f.flush()
                print(c["id"], cond, repr(text if error is None else error))


if __name__ == "__main__":
    main()
