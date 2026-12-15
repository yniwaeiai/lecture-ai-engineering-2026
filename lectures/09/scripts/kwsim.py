"""基礎で実際に呼ばれた keyword_search を、検索の SQL だけ変えてオフラインで再生する（LLM は呼ばない）。
名指しした回の教材が上位に何件入るかを、案ごとに数える。demo-api のディレクトリで uv run python で実行する。"""
import json, os, re, sqlite3, sys
sys.path.insert(0, ".")
from src.infrastructure.retrieval.sqlite_retriever import _tokenize, _escape_like
c = sqlite3.connect("data/index.sqlite")
kan = {"一": 1, "二": 2, "三": 3}
def nums(s):
    return {int(n) for n in re.findall(r"第(\d+)回", s)} | {kan[k] for k in re.findall(r"第([一二三])回", s)}
def run(query, scope, variant, top_k=5):
    words = _tokenize(query)
    like = lambda col: [f"{col} LIKE ? ESCAPE '\\'" for _ in words]
    pats = [f"%{_escape_like(w)}%" for w in words]
    body = "b.content" if variant in ("base", "top8", "tiebreak") else "(m.title || ' ' || b.content)"
    hit = " + ".join(f"CASE WHEN {x} THEN 1 ELSE 0 END" for x in like(body))
    thit = " + ".join(f"CASE WHEN {x} THEN 1 ELSE 0 END" for x in like("m.title"))
    where = "(" + " OR ".join(like(body)) + ")"
    params = pats + pats
    order = "hit DESC, b.rowid DESC"
    if variant == "tiebreak":
        order = f"hit DESC, ({thit}) DESC, b.rowid DESC"; params = pats + pats
    sql = f"SELECT m.lecture_slug, ({hit}) AS hit FROM blocks b JOIN materials m ON m.id=b.material_id WHERE {where} AND m.course_slug='aie-2026'"
    # パラメータの順序：SELECT の hit → WHERE →（スコープ）→ ORDER の thit
    p = pats + pats
    if scope != "course":
        sql += " AND m.lecture_slug = ?"; p.append(scope)
    if variant == "tiebreak":
        p += pats
    sql += f" ORDER BY {order} LIMIT {8 if variant == 'top8' else top_k}"
    return [r[0] for r in c.execute(sql, p)]
# 同じ質問文（q16/q17）は、トレースに出てきた順に questions.json の順で割り当てる
qlist = json.load(open(os.environ.get("QUESTIONS", "questions.json")))
byq = {}
for q in qlist:
    byq.setdefault(q["q"], []).append(q["scope"])
seen = {}
calls = []
for line in open(sys.argv[1]):
    r = json.loads(line)
    i = seen.get(r["question"], 0); seen[r["question"]] = i + 1
    sc = byq[r["question"]][min(i, len(byq[r["question"]]) - 1)]
    for tc in r["tool_calls"]:
        if tc["name"] == "keyword_search" and nums(tc["args"]["query"]):
            calls.append((tc["args"]["query"], sc))
for v in ["base", "top8", "title", "tiebreak"]:
    tot = ok = 0; detail = []
    for q, s in calls:
        got = run(q, s, v); want = nums(q)
        k = sum(1 for g in got if g.startswith("lecture-") and int(g[-2:]) in want)
        tot += len(got); ok += k; detail.append(f"{k}/{len(got)}")
    print(f"{v:<9} 名指しした回 {ok}/{tot}  ", " ".join(detail))
