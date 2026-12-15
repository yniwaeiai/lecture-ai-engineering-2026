"""keyword_search の呼び出しごとに、質問が名指しした回の教材が何件返ったかを数える。"""
import json, os, re, sqlite3, sys
c = sqlite3.connect(os.environ.get("INDEX_DB", "data/index.sqlite"))
lec = {bid: ls for bid, ls in c.execute("select b.id, m.lecture_slug from blocks b join materials m on m.id=b.material_id")}
kan = {"一": 1, "二": 2, "三": 3}
def nums(s):
    out = {int(n) for n in re.findall(r"第(\d+)回", s)}
    out |= {kan[k] for k in re.findall(r"第([一二三])回", s)}
    return out
tot = hit = 0
for line in open(sys.argv[1]):
    r = json.loads(line)
    for tc in r["tool_calls"]:
        if tc["name"] != "keyword_search":
            continue
        want = nums(tc["args"]["query"])
        if not want:
            continue
        got = [lec[x["block_id"]] for x in tc["results"]]
        ok = sum(1 for g in got if g.startswith("lecture-") and int(g[-2:]) in want)
        tot += len(got); hit += ok
        print(f"{tc['args']['query'][:28]:<28} 名指し={sorted(want)} 該当回 {ok}/{len(got)}  返った回={[g.replace('lecture-','') for g in got]}")
print(f"合計: 名指しした回の教材 {hit}/{tot}")
