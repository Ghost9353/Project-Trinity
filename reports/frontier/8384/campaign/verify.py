"""Offline replay of Frontier 8384. Only covers this trade-only campaign."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ("Shadow", "Nova", "Rasputin")
TOWNS = ("Westhaven", "Highridge", "Reedbank")
START = dict(people=28, capacity=30, food=42, wood=25, morale=66,
             farms=2, tech=0, walls=0, score=192)
BUILD = {"Farm": ("farms", 18, 1), "Homes": ("capacity", 14, 6),
         "Research": ("tech", 16, 1), "Palisade": ("walls", 12, 1)}
EFFECT = {"Fire": "wood", "Illness": "morale", "Blight": "food"}


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def require(test, message):
    if not test:
        raise ValueError(message)


def caps(year):
    return dict(farms=5 + year, capacity=54 + 6 * year, tech=4 + year, walls=4)


def score(t):
    return (3 * t["people"] + t["morale"] + 5 * t["farms"] + 8 * t["tech"]
            + 4 * t["walls"] + t["capacity"] // 3 + min(20, t["food"] // 3)
            + min(15, t["wood"] // 3))


def legal(t, project, year):
    if project in BUILD:
        field, cost, step = BUILD[project]
        return t["wood"] >= cost and t[field] + step <= caps(year)[field]
    return project in ("Harvest", "Logging") or (project == "Feast" and t["food"] >= 10)


def check(t, row, y, m, i):
    where = f"Year {y} month {m} {NAMES[i]}"
    require(row["governor"] == NAMES[i] and int(row["year"]) == y, where)
    for key, value in t.items():
        require(int(row[key]) == value, f"{where} {key} should be {value}")


def replay(mode="recorded", early=0):
    orders, events, standings = map(read, ("months", "events", "standings"))
    require((len(orders), len(events), len(standings)) == (219, 72, 18), "Row count")
    towns = [START.copy() for _ in NAMES]
    trust = {(0, 1): 0, (0, 2): 0, (1, 2): 0}
    for i, row in enumerate(orders[:3]):
        require(row["town"] == TOWNS[i] and row["month"] == "0", "Start")
        check(towns[i], row, 1, 0, i)
    # Moving up to three research orders into Year 5 frees one slot per wall.
    plan = ["Homes"] + ["Research"] * (7 - early) + ["Farm"] * 3 + ["Palisade"] * (1 + early)
    history = []
    for n, e in enumerate(events):
        y, m = n // 12 + 1, n % 12 + 1
        seed = 1 + (8383 + 7919 * (y - 1)) % 9999
        day = (31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365)[m - 1]
        require([int(e[k]) for k in ("year", "month", "seed", "day")] == [y, m, seed, day],
                f"Calendar mismatch on turn {n + 1}")
        require((e["effect"] in EFFECT and e["town"] in TOWNS and e["loss"] == "10")
                or (not e["effect"] and not e["town"] and e["loss"] == "0"), "Event")
        rows = orders[3 * n + 3:3 * n + 6]
        trades = []
        for i, (t, row) in enumerate(zip(towns, rows)):
            require(row["town"] == TOWNS[i] and int(row["month"]) == m, "Town or month")
            project = row["project"]
            if i == 0:
                if mode == "homes" and (y, m) == (6, 1):
                    project = "Homes"
                if mode == "alternatives" and y == 6:
                    alt = row["shadow_alternative"]
                    require(alt in ("Homes", "Research", "Logging"), "Missing alternative")
                    if legal(t, alt, y):
                        project = alt
                if mode == "plan":
                    if y == 5 and m > 12 - early:
                        project = "Research"
                    if y == 6:
                        project = plan[m - 1]
            require(legal(t, project, y), f"Illegal {project} in {y}/{m} for {TOWNS[i]}")
            if project in BUILD:
                field, cost, step = BUILD[project]
                t["wood"] -= cost
                t[field] += step
            elif project == "Harvest":
                t["food"] += 20
            elif project == "Logging":
                t["wood"] += 18
            else:
                t["food"] -= 10
                t["morale"] += 14
            t["wood"] += 3
            t["food"] += max(0, 8 + 4*t["farms"] + 2*t["tech"] + t["people"]//5
                             + int(e["yield_delta"]))
            if e["town"] == TOWNS[i]:
                field = EFFECT[e["effect"]]
                t[field] = max(0, t[field] - int(e["loss"]))
            j = TOWNS.index(row["trade_to"])
            require(i != j, "Self trade")
            trades.append(tuple(sorted((i, j))))

        old = trust.copy()
        for pair in trades:
            for i in pair:
                towns[i]["food"] += 8 if old[pair] >= 2 else 5
                towns[i]["wood"] += 3
            trust[pair] = min(3, trust[pair] + 1)
        for i, t in enumerate(towns):
            t["food"] -= t["people"]
            require(t["food"] >= 0, "Food shortage outside this replay's scope")
            t["morale"] += 2 if t["food"] >= 18 else -2
            growth = 2 if t["morale"] >= 62 and t["food"] >= 18 else int(t["morale"] >= 48)
            t["people"] = min(t["capacity"], t["people"] + growth)
            t["morale"] = max(0, min(100, t["morale"]))
            t["score"] = score(t)
            if mode == "recorded" or i != 0:
                check(t, rows[i], y, m, i)
        if m == 12 and mode == "recorded":
            for i, t in enumerate(towns):
                row = standings[3 * (y - 1) + i]
                check(t, row, y, m, i)
                rank = 1 + sum(q["score"] > t["score"] for q in towns)
                require(int(row["rank"]) == rank, "Rank mismatch")
        history.append([t.copy() for t in towns])
    return history


def main():
    recorded = replay()
    print("Verified 216 monthly town results and 18 year-end records across 2,190 days.")
    print("Year   Shadow   Nova   Rasputin")
    for y, group in enumerate(recorded[11::12], 1):
        print(f"{y:4}" + "".join(f"{t['score']:8}" for t in group))
    # Upper bound at each start. Credit all six additional residents immediately.
    # In September two existing spaces are also vacant, so allow those for free.
    print("Fixed replays for Westhaven")
    for scenario, expected in (("homes", 499), ("alternatives", 555)):
        result = replay(scenario)[-1][0]
        require(result["score"] == expected, scenario)
        print(scenario, result["score"])
    for early in range(4):
        t = recorded[59 - early][0]
        require(t["morale"] == 100 and t["food"] >= 60 and t["wood"] >= 45, "Resource caps")
        gains = []
        for field, pts, size in (("capacity", 20, 6), ("tech", 8, 1),
                                 ("farms", 5, 1), ("walls", 4, 1)):
            gains.extend([pts] * ((caps(6)[field] - t[field]) // size))
        base = t["score"] + 3 * (t["capacity"] - t["people"])
        bound = base + sum(sorted(gains, reverse=True)[:12 + early])
        result = replay("plan", early)[-1][0]
        require(bound == result["score"] == 574 + 4 * early, "Bound not attained")
        print(f"{12 + early} turns: {bound} points, {result['food']} food remaining")


if __name__ == "__main__":
    main()
