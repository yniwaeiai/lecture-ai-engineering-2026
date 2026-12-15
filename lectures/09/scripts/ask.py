"""open-quri の demo-api に質問を 1 問ずつ新規スレッドで送り、回答と所要時間を JSONL に残す。

画面（learning-app）から送るのと同じ POST /v1/chat を使う。トレースは demo-api 側の
data/traces.jsonl に残るので、ここでは回答本文と送信結果だけを記録する。

使い方:
  python ask.py questions.json out.jsonl [--ids q01,q02] [--interval 35]
questions.json は [{"id": "q01", "q": "...", "scope": "course" | "lecture-07"}, ...]
"""

import argparse
import json
import time
import urllib.request
import uuid

API = "http://127.0.0.1:8001/v1/chat"
COURSE = "aie-2026"


def scope_of(s: str) -> dict:
    if s == "course":
        return {"type": "course", "course_slug": COURSE}
    return {"type": "lecture", "course_slug": COURSE, "lecture_slug": s}


def ask(question: str, scope: str) -> dict:
    body = {
        "message": question,
        "request_token": str(uuid.uuid4()),
        "scope": scope_of(scope),
        "references": [],
    }
    req = urllib.request.Request(
        API,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Accept": "text/event-stream"},
    )
    t0 = time.time()
    events = []
    with urllib.request.urlopen(req, timeout=300) as r:
        for raw in r:
            line = raw.decode("utf-8").rstrip("\n")
            if line.startswith("data:"):
                payload = line[5:].strip()
                try:
                    events.append(json.loads(payload))
                except json.JSONDecodeError:
                    events.append(payload)
    text = "".join(
        e.get("delta", "") for e in events if isinstance(e, dict) and e.get("type") == "text-delta"
    )
    errors = [e for e in events if isinstance(e, dict) and "error" in str(e.get("type", ""))]
    return {"answer": text, "wall_s": round(time.time() - t0, 2), "errors": errors, "events": events}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("questions")
    p.add_argument("out")
    p.add_argument("--ids", default="")
    p.add_argument("--interval", type=float, default=35.0)
    a = p.parse_args()
    qs = json.load(open(a.questions, encoding="utf-8"))
    if a.ids:
        want = a.ids.split(",")
        qs = [q for q in qs if q["id"] in want]
    for i, q in enumerate(qs):
        if i:
            time.sleep(a.interval)
        res = ask(q["q"], q.get("scope", "course"))
        rec = {"id": q["id"], "q": q["q"], "scope": q.get("scope", "course"), **res}
        with open(a.out, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(q["id"], res["wall_s"], "s", len(res["answer"]), "chars", "ERR" if res["errors"] else "")


if __name__ == "__main__":
    main()
