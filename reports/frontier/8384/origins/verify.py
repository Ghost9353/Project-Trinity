"""Audit the published derived tables; does not execute the simulation engine."""
import csv
import hashlib
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_SHA256 = "bdd90932f57ae8e7cda1c9546c5ee99e0c43cf3add41f3cc7096588549876904"

def read_csv(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def days(raw):
    return tuple(int(day.strip()) for day in raw.split("/") if day.strip())

def gifts(row):
    return frozenset([("R", d) for d in days(row["Rasputin delivery days"])]
                     + [("S", d) for d in days(row["Shadow delivery days"])])

def verify():
    path = HERE / "Highridge-8384-Replays.csv"
    require(hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_SHA256, "CSV hash")
    rows = read_csv(path.name)
    require(len(rows) == 1920, "Scenario count")
    require(all(r["Seed"] == "8384" for r in rows), "Seed")
    opportunities = [("R", d) for d in (159,166,173,180,187)] + [
        ("S", d) for d in (160,167,174,181,188)]
    all_choices = {frozenset(c) for n in range(11) for c in combinations(opportunities,n)}
    small_choices = {c for c in all_choices if len(c) <= 2}
    exchange = [r for r in rows if not r["Nova duty changed to Build on day"]]
    combined = [r for r in rows if r["Nova duty changed to Build on day"]]
    require(len(exchange) == 1024 and {gifts(r) for r in exchange} == all_choices,
            "Complete exchange grid")
    require(len(combined) == 896, "Combined count")
    build_days = {int(r["Nova duty changed to Build on day"]) for r in combined}
    require(len(build_days) == 16, "Build-day count")
    for day in build_days:
        subset = [r for r in combined if int(r["Nova duty changed to Build on day"]) == day]
        require(len(subset) == 56 and {gifts(r) for r in subset} == small_choices,
                f"Combined grid for day {day}")
    for r in rows:
        require(int(r["Exchange changes"]) == len(gifts(r)), "Gift count")
        require(int(r["Rations sent"]) == 8 * len(gifts(r)), "Gift rations")
        require(int(r["Donor missed rations by day 300"]) == 0, "Donor shortage")
        require(int(r["Donor deaths by day 300"]) == 0, "Donor deaths")
    baseline = [r for r in exchange if r["Scenario"] == "Recorded baseline"]
    require(len(baseline) == 1 and not gifts(baseline[0]), "Baseline")
    require(baseline[0]["First death among Leo Owen Arlo"] == "188", "Baseline death day")
    require(all(r["Original three dead by day 300"] == "3" for r in exchange),
            "Gift-only outcomes")
    require(all(r["First death among Leo Owen Arlo"] == "198" for r in exchange
                if len(gifts(r)) == 1), "Single gift outcomes")
    successful = [r for r in combined if r["Highridge deaths by day 300"] == "0"]
    require(len(successful) == 4 and all(r["Original three dead by day 300"] == "0"
            and len(gifts(r)) == 2 for r in successful), "Combined outcomes")
    actual = {(int(r["Nova duty changed to Build on day"]), days(r["Rasputin delivery days"])[0],
               days(r["Shadow delivery days"])[0], int(r["Highridge residents day 300"]),
               int(r["Highridge food day 300"])) for r in successful}
    require(actual == {(161,159,160,9,386),(168,166,167,9,268),
                       (174,173,174,4,176),(181,187,181,9,84)}, "Successful cases")
    camps = read_csv("day-300.csv")
    for key, expected in {"residents":23,"households":8,"deaths":3,"calls":127,"applied":114}.items():
        require(sum(int(r[key]) for r in camps) == expected, key)
    print("PASS: exact CSV hash; 1,024 exchange-only/baseline and 896 combined scenarios.")
    print("PASS: four combined successes; donor outcomes and day-300 totals checked.")

if __name__ == "__main__":
    verify()
