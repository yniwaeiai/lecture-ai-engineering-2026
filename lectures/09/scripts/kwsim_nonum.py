"""番号のない keyword_search で、同点を資料名で割る案（tiebreak）が結果を変えるかを確かめる。"""
import os, sys, json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kwsim.py")).read().split("for v in [")[0])
def ids(query, scope, variant):
    words = _tokenize(query); pats = [f"%{_escape_like(w)}%" for w in words]
    like = lambda col: [f"{col} LIKE ? ESCAPE '\\'" for _ in words]
    hit = " + ".join(f"CASE WHEN {x} THEN 1 ELSE 0 END" for x in like("b.content"))
    thit = " + ".join(f"CASE WHEN {x} THEN 1 ELSE 0 END" for x in like("m.title"))
    sql = (f"SELECT b.id, m.title, ({hit}) AS hit FROM blocks b JOIN materials m ON m.id=b.material_id "
           f"WHERE ({' OR '.join(like('b.content'))}) AND m.course_slug='aie-2026'")
    p = pats + pats
    if scope != "course":
        sql += " AND m.lecture_slug=?"; p.append(scope)
    if variant == "base":
        order = "hit DESC, b.rowid DESC"
    else:
        order = f"hit DESC, ({thit}) DESC, b.rowid DESC"; p += pats
    return [(r[0][:8], r[1][:14]) for r in c.execute(sql + f" ORDER BY {order} LIMIT 5", p)]
seen = {}; changed = total = 0
for line in open(sys.argv[1]):
    r = json.loads(line); i = seen.get(r["question"], 0); seen[r["question"]] = i + 1
    sc = byq[r["question"]][min(i, len(byq[r["question"]]) - 1)]
    for tc in r["tool_calls"]:
        if tc["name"] != "keyword_search" or nums(tc["args"]["query"]):
            continue
        a = ids(tc["args"]["query"], sc, "base"); b = ids(tc["args"]["query"], sc, "tiebreak")
        total += 1
        same = [x[0] for x in a] == [x["block_id"][:8] for x in tc["results"]]
        changed += a != b
        print(f"{tc['args']['query'][:26]:<26} 再生=実際:{same} 変化:{a != b}")
        if a != b:
            print("   base:", a); print("   tieb:", b)
print("番号なしの呼び出し", total, "件中、結果が変わる", changed, "件")
