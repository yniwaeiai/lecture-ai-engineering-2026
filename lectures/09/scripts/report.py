"""traces.jsonl を 1 問ずつ読みやすく並べ、合計（秒数・トークン）も出す。

使い方:
  python report.py traces.jsonl [--full] [--ids q01,q02] [--questions questions.json]
--questions を渡すと、質問文から q 番号を引いて見出しに付ける。
"""

import argparse
import json
import statistics


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("traces")
    p.add_argument("--full", action="store_true", help="回答本文を省略せずに出す")
    p.add_argument("--ids", default="")
    p.add_argument("--questions", default="")
    p.add_argument("--summary", action="store_true", help="合計だけを出す")
    a = p.parse_args()
    recs = [json.loads(l) for l in open(a.traces, encoding="utf-8") if l.strip()]
    qid = {}
    if a.questions:
        for q in json.load(open(a.questions, encoding="utf-8")):
            qid.setdefault(q["q"], []).append(q["id"])
    # 同じ質問文（q16/q17 のようにスコープ違い）は出てきた順に割り当てる
    used: dict[str, int] = {}
    rows = []
    for r in recs:
        ids = qid.get(r["question"], ["?"])
        i = used.get(r["question"], 0)
        used[r["question"]] = i + 1
        rid = ids[min(i, len(ids) - 1)]
        rows.append((rid, r))
    want = set(a.ids.split(",")) if a.ids else None
    if not a.summary:
        for rid, r in rows:
            if want and rid not in want:
                continue
            print(f"===== {rid} {r['question']}")
            for tc in r.get("tool_calls", []):
                print(f"  [call] {tc['name']}({json.dumps(tc.get('args'), ensure_ascii=False)})")
                for res in tc.get("results", []):
                    print(
                        f"     {res['block_id'][:8]} {res['title'][:22]:<22} "
                        f"{res['retrieval_source']:<7} {res['score']:.2f} vis={int(res['visible'])}"
                    )
            b = r.get("answer_basis", {})
            print(
                f"  [basis] {b.get('answer_type')} 申告{len(b.get('declared_ids') or [])} "
                f"採用{len(b.get('accepted_ids') or [])} 外した{b.get('rejected')}"
            )
            print(f"  [cite] {[c['title'] for c in r.get('citations', [])]}")
            ans = r.get("answer", "")
            print("  [answer] " + (ans if a.full else ans[:300].replace("\n", " ")))
            print(
                f"  [stats] {r.get('elapsed_s')}s in={r['usage']['input_tokens']} "
                f"out={r['usage']['output_tokens']} prompt={r['versions']['system_prompt_sha256']} "
                f"model={r['versions']['model']}"
            )
    el = [r["elapsed_s"] for _, r in rows]
    it = [r["usage"]["input_tokens"] for _, r in rows]
    ot = [r["usage"]["output_tokens"] for _, r in rows]
    if rows:
        print(
            json.dumps(
                {
                    "件数": len(rows),
                    "秒数": round(sum(el), 1),
                    "秒数_中央値": statistics.median(el),
                    "入力トークン": sum(it),
                    "出力トークン": sum(ot),
                    "prompt": sorted({r["versions"]["system_prompt_sha256"] for _, r in rows}),
                    "model": sorted({r["versions"]["model"] for _, r in rows}),
                },
                ensure_ascii=False,
            )
        )


if __name__ == "__main__":
    main()
