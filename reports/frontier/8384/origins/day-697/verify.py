"""Check the published Origins tables with Python 3.11+. No network or game needed."""
from collections import Counter
from itertools import product
from pathlib import Path
import csv
import hashlib

ROOT = Path(__file__).resolve().parent
SITES = ("Westhaven", "Highridge", "Reedbank")


def check(ok, label):
    if not ok:
        raise ValueError("Check failed for " + label)


def table(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def indexed(name, fields, keys):
    rows = list(table(name))
    by_key = {tuple(r[f] for f in fields): r for r in rows}
    expected = {tuple(map(str, key)) for key in keys}
    check(len(rows) == len(by_key) and by_key.keys() == expected, name + " coverage")
    return by_key


def totals(row, metric, day=697):
    return sum(int(row[f"{site}_{metric}_{day}"]) for site in "WHR")


def run():
    # Canonicalize text line endings so the check also works on a Windows checkout.
    for line in (ROOT / "data.sha256").read_text(encoding="ascii").splitlines():
        digest, filename = line.split()
        content = (ROOT / filename).read_bytes().replace(b"\r\n", b"\n")
        check(hashlib.sha256(content).hexdigest() == digest, filename + " checksum")
    data = indexed("daily_measures", ["day", "site"], product(range(698), SITES))

    def count(day, field):
        return sum(int(data[str(day), site][field]) for site in SITES)

    scores = []
    for day in range(698):
        checks = count(day, "local_checks") + min(count(day, "births"), 3)
        # No valley-born child died or left in the recorded interval.
        for site in SITES:
            r = data[str(day), site]
            n = 1 + int(r["arrivals"]) + int(r["births"]) - int(r["departures"]) - int(r["deaths"])
            check(n == int(r["population"]), f"census {site} {day}")
            check(int(r["food"]) // n == int(r["food_days"]), f"food {site} {day}")
            check(int(r["valley_checks"]) == checks, f"score {day}")
            check(int(r["valley_gift_rations"]) == (8 if day >= 649 else 0), "gift day")
        scores.append(checks)
    check([i for i, n in enumerate(scores) if n == 24] == list(range(573, 698)), "full score streak")
    for d, expected in {300:(23,8,0,3,21), 525:(29,8,2,17,23), 697:(31,11,4,17,24)}.items():
        actual = tuple(count(d, x) for x in ("population","households","births","deaths")) + (scores[d],)
        check(actual == expected, f"day {d}")
    cohorts = indexed("cohorts", ["day","site"], product((300,335,394,404,525,573,649,697), SITES))
    for (d, site), row in cohorts.items():
        check(row["residents"] == data[d,site]["population"], "cohort size")
        for k in ("births","arrivals","deaths","departures","missed_rations"):
            check(int(row[k+"_since_300"]) == int(data[d,site][k])-int(data["300",site][k]), "cohort flow")
    check(sum(int(cohorts["525",s]["retained_from_300"]) for s in SITES)==11, "day 300 cohort")
    print("Recorded run passed. 31 residents, 17 deaths since founding, 125 days at 24/24.")

    orders = list(table("decision_context"))
    applied = [r for r in orders if r["applied"]]
    check(len(orders)==313 and len(applied)==284, "orders")
    check([(r["founder"],r["applied"],r["exchange"]) for r in applied if r["exchange"]!="Hold"]
          == [("Nova","649","Gift to Westhaven")], "only gift")
    options = {}
    for name in ("Shadow","Nova"):
        options[name] = {r["applied"]:r["duty"] for r in applied if r["founder"]==name
                         and r["garden_selected"]=="1" and r["duty"]!="Build" and 301<=int(r["applied"])<=404}
    check([len(m) for m in options.values()]==[15,11], "eligible orders")
    grid = indexed("build_timing", ["shadow_day","nova_day"],
                   product(["0",*options["Shadow"]],["0",*options["Nova"]]))
    for key, r in grid.items():
        for who, d in zip(options, key):
            check(options[who].get(d,"")==r[who.lower()+"_from"], "prior duty")
        check(int(r["score_697"])==24 and not r["first_drop_after_full"], "all paths held")
        check(int(r["days_at_24"])==698-int(r["first_full_score"]), "full days")
        check(totals(r,"losses",525)==totals(r,"losses"), "later losses")
    check(Counter(int(r["first_full_score"]) for r in grid.values())=={521:84,573:108}, "first full day")
    check(Counter(totals(r,"losses") for r in grid.values())=={0:21,6:40,7:16,8:34,14:72,16:9}, "distribution")
    check(sum(totals(r,"missed")==0 for r in grid.values())==12, "no missed rations")
    expected = {("0","0"):(14,401,573,31), ("322","0"):(6,202,521,33),
                ("0","322"):(8,199,573,33), ("322","322"):(0,0,521,35)}
    comparison = indexed("day_322", ["shadow_day","nova_day","day"],
                         product(("0","322"),("0","322"),range(301,698)))
    for key, outcome in expected.items():
        r = grid[key]
        result = (totals(r,"losses"),totals(r,"missed"),int(r["first_full_score"]),int(r["residents_697"]))
        check(result==outcome, "day 322 comparison")
        path = [comparison[(*key,str(day))] for day in range(301,698)]
        end = path[-1]
        metrics = (int(end["deaths_since_300"]),int(end["missed_since_300"]),
                   min(int(o["day"]) for o in path if o["score"]=="24"),
                   sum(int(end[s.lower()+"_population"]) for s in SITES))
        check(metrics==result, "daily trace vs grid")
        for row in path:
            day = int(row["day"])
            if key==("0","0") or day<322:
                check(int(row["deaths_since_300"])==count(day,"deaths")-3, "recorded deaths")
                check(int(row["missed_since_300"])==count(day,"missed_rations")-34, "recorded missed")
                check(int(row["score"])==scores[day], "recorded score")
    print("192 garden timings passed. All reached 24/24. Deaths after day 300 ranged from 0 to 16.")

    x = list(table("first_crisis"))
    masks = {"".join(bits) for bits in product("KG",repeat=10)}
    days = {a["nova_build_day"] for a in x} - {"0"}
    combos = {(m,"0") for m in masks} | {(m,d) for d in days for m in masks if m.count("G")<=2}
    check(len(days)==16 and len(x)==1920 and {(a["gifts"],a["nova_build_day"]) for a in x}==combos, "first crisis")
    check(all(a["gifts"].count("G")==int(a["transfers"]) for a in x), "gift counts")
    check(all(a["H_original_three_lost"]=="3" for a in x if a["nova_build_day"]=="0"), "first gift-only cases")
    check({(a["nova_build_day"],a["gifts"]) for a in x if a["H_losses"]=="0"}==
          {("161","GGKKKKKKKK"),("168","KKGGKKKKKK"),("174","KKKKGGKKKK"),("181","KKKKKKKGGK")}, "four combinations")
    winter = indexed("winter_gifts", ["orders"], (("".join(c),) for c in product("KWH",repeat=6)))
    for (m,), a in winter.items():
        check(int(a["transfers"])==6-m.count("K"), "winter transfer count")
        check((a["W_losses"],a["H_losses"],a["R_losses"],a["same_residents_lost"])==("8","6","0","1"), "winter deaths")
    gift = indexed("gift_effect", ["day","site"], product(range(649,698), SITES))
    g = gift["649","Westhaven"]
    check((g["observed_food"],g["hold_food"],g["observed_trust"],g["hold_trust"])==("386","386","91","88"), "gift effect")
    skipped = [r for r in table("case_checks") if r["changes"].endswith("No ceremony")]
    check(len(skipped)==3 and all(r["H_losses"]=="8" for r in skipped), "Hearth service tests")
    print("1,920 first-crisis cases, 729 winter gift patterns, service tests and day 649 comparison passed.")
    print("This checks published tables. It does not run the private simulator or call a model.")


if __name__ == "__main__":
    run()
