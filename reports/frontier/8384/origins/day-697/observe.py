"""Read-only winter comparison for the original 8384 run. Use on a private ZIP locally."""
import argparse
import csv
import io
import json
from pathlib import Path
import zipfile

BASE = Path(__file__).resolve().parent
CAMPS = ("Westhaven", "Highridge", "Reedbank")
FIELDS = {"population":"population","households":"households","food":"food","foodDays":"food_days",
          "births":"births","deaths":"deaths","arrivals":"arrivals","departures":"departures",
          "shortRations":"missed_rations","health":"health","trust":"trust","water":"water"}


def require(ok):
    if not ok:
        raise ValueError("Incompatible data, incomplete days or changed history")


def read(z, name):
    info = z.getinfo(name)
    require(info.file_size < 64*1024*1024 and z.namelist().count(name)==1)
    with z.open(info) as data:
        return data.read().decode("utf-8-sig")


def report(archive):
    with zipfile.ZipFile(archive) as z:
        s = json.loads(read(z, "Current-state.json"))
        end = s["day"]
        require(s["seed"]==8384 and s["version"]=="origins-1.1" and s["mode"]=="Ollama" and end>=697)
        require(s.get("firstMet")==573)
        through = min(end,1095)
        def rows(name):
            return csv.DictReader(io.StringIO(read(z, name)))
        timeline = {}
        for r in rows("Timeline.csv"):
            d, c = int(r["day"]), r["site"]
            if d > through:
                continue
            require(c in CAMPS and d >= 0 and (d,c) not in timeline)
            timeline[d,c] = {k:int(r[k]) for k in FIELDS}
            timeline[d,c]["gardens"] = int(json.loads(r["buildings"]).get("Garden",0))
        require(len(timeline)==3*(through+1))
        with (BASE / "daily_measures.csv").open(encoding="utf-8-sig",newline="") as f:
            base = list(csv.DictReader(f))
            require(len(base)==2094)
            for old in base:
                now = timeline[int(old["day"]),old["site"]]
                require(all(now[k]==int(old[v]) for k,v in FIELDS.items()))
                require(now["gardens"]==int(old["gardens"]))
        ids = {}
        for r in rows("Daily-people.csv"):
            d = int(r["day"])
            if d in {334,424,697,699,min(through,789),through}:
                require(r["site"] in CAMPS)
                ids.setdefault((d,r["site"]),set()).add(int(r["id"]))
        gifts = []
        for event in rows("Events.csv"):
            if event["kind"]=="Exchange" and int(event["food"] or 0)<0:
                require(0<=int(event["target"])<len(CAMPS))
                gifts.append((int(event["day"]), CAMPS[int(event["target"])],-int(event["food"])))
    require([g for g in gifts if g[0]<=697]==[(649,"Westhaven",8)])
    for (d,c), residents in ids.items():
        require(len(residents)==timeline[d,c]["population"])
    def interval(start, stop, label):
        if through < start:
            return {"interval":label, "status":"pending"}
        at = min(stop, through)
        result = {"interval":label, "from_day":start, "through_day":at,
                  "status":"complete" if at==stop else "partial", "sites":{}}
        ending = set().union(*(ids[at,site] for site in CAMPS))
        for c in CAMPS:
            a, b = timeline[start-1,c],timeline[at,c]
            days = range(start,at+1)
            short = [d for d in days if timeline[d,c]["shortRations"]>timeline[d-1,c]["shortRations"]]
            fed = [(d,n) for d,target,n in gifts if target==c and d in days]
            result["sites"][c] = {
                "opening_population":a["population"], "closing_population":b["population"],
                "retained_in_valley":len(ids[start-1,c]&ending),
                "deaths":b["deaths"]-a["deaths"],"departures":b["departures"]-a["departures"],
                "births":b["births"]-a["births"], "arrivals":b["arrivals"]-a["arrivals"],
                "opening_gardens":a["gardens"],"closing_gardens":b["gardens"],
                "minimum_food_days":min(timeline[d,c]["foodDays"] for d in days),
                "first_short_day":short[0] if short else None, "days_short":len(short),
                "missed_rations":b["shortRations"]-a["shortRations"],
                "gift_rations_received":sum(n for _,n in fed),
                "gift_rations_after_short_day":sum(n for d,n in fed
                    if timeline[d-1,c]["shortRations"]>timeline[d-2,c]["shortRations"])
            }
        return result
    verdict = s.get("verdict")
    if end>=1095:
        require(verdict and verdict["day"]==1095 and type(verdict["met"]) is bool)
    return {"seed":8384,"export_day":end,"day_1095_goals_met":verdict["met"] if end>=1095 else None,
            "windows":[interval(335,424,"previous winter"),interval(700,789,"next winter"),
                       interval(698,1095,"since the report")]}


if __name__=="__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("archive", type=Path)
    try:
        print(json.dumps(report(args.parse_args().archive), indent=2))
    except (ValueError, KeyError, IndexError, OSError, TypeError, zipfile.BadZipFile, RuntimeError, csv.Error):
        args.error("Use an intact original Classic 1.1 run ZIP with the published day 697 history and tables.")
