"""2 つのトレース（前・後）を質問ごとに並べる。使い方: python compare.py before.jsonl after.jsonl"""
import json, os, sys, statistics
qs = json.load(open(os.environ.get("QUESTIONS", "questions.json")))
byq = {}
for q in qs:
    byq.setdefault(q["q"], []).append(q["id"])
def key(path):
    seen, out = {}, {}
    for l in open(path):
        r = json.loads(l); i = seen.get(r["question"], 0); seen[r["question"]] = i + 1
        out[byq[r["question"]][i]] = r
    return out
b, d = key(sys.argv[1]), key(sys.argv[2])
calls_b = calls_d = 0
print("id   秒(前→後)     入力(前→後)        出力(前→後)  検索(前→後) 返ったブロック(前→後)")
for k in sorted(b):
    x, y = b[k], d[k]
    nb = sum(len(t["results"]) for t in x["tool_calls"]); nd = sum(len(t["results"]) for t in y["tool_calls"])
    calls_b += len(x["tool_calls"]); calls_d += len(y["tool_calls"])
    print(f"{k}  {x['elapsed_s']:>4}→{y['elapsed_s']:<5} {x['usage']['input_tokens']:>6}→{y['usage']['input_tokens']:<6} "
          f"{x['usage']['output_tokens']:>4}→{y['usage']['output_tokens']:<4} {len(x['tool_calls'])}→{len(y['tool_calls'])}   {nb}→{nd}")
print("検索の呼び出し合計", calls_b, "→", calls_d)
eb = [b[k]["elapsed_s"] for k in b]; ed = [d[k]["elapsed_s"] for k in d]
print("秒 合計", round(sum(eb), 1), "→", round(sum(ed), 1), " 中央値", statistics.median(eb), "→", statistics.median(ed))
same = [k for k in b if len(b[k]["tool_calls"]) == len(d[k]["tool_calls"])]
print("検索回数が同じ質問", len(same), "問の秒 合計", round(sum(b[k]["elapsed_s"] for k in same), 1), "→", round(sum(d[k]["elapsed_s"] for k in same), 1),
      " 入力", sum(b[k]["usage"]["input_tokens"] for k in same), "→", sum(d[k]["usage"]["input_tokens"] for k in same))
