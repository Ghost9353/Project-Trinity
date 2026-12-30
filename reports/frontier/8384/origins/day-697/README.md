# Three Minds, One Valley

**Project Trinity Lab · Frontier Origins Report 001 · Seed 8384 · Through simulated day 697**  
December 29, 2026 · Classic 1.1 · The formal assessment is on day 1,095.

[Read the 12-page report](Three-Minds-One-Valley-Day-697.pdf) · [Explore all 192 paths](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/#origins) · [Next winter and the planned experiment](NEXT.md)

**The valley reached 24 out of 24 goals on day 573 and held that score for 125 days.** In the winter before that milestone, 14 residents died. The score measured the homes, food, families and infrastructure in place at the time of assessment. It had no memory of those losses.

## The recorded run

Three local Qwen models directed the work of three fictional founders. The game ran between replies, assigned routine work and could override orders for survival. The host applied 284 orders from 313 calls. The record shows no player or Director intervention.

| Checkpoint | Residents | Partnered households | Living children born here | Deaths since founding | Goals met |
| --- | ---: | ---: | ---: | ---: | ---: |
| Day 300 | 23 | 8 | 0 | 3 | 21/24 |
| Day 525 | 29 | 8 | 2 | 17 | 23/24 |
| Day 697 | 31 | 11 | 4 | 17 | 24/24 |

Only 11 of the 23 residents on day 300 remained on day 525. Eighteen people arrived and two children were born. Winter claimed 12 people from the day 300 census and two newcomers. No one left during this interval.

| Founder | Camp | People on day 697 | Gardens | Births | Deaths |
| --- | --- | ---: | ---: | ---: | ---: |
| Shadow | Westhaven | 9 | 13 | 0 | 8 |
| Nova | Highridge | 9 | 4 | 0 | 9 |
| Rasputin | Reedbank | 13 | 14 | 4 | 0 |

The only food gift came on day 649 during a flood. Nova sent eight rations to Shadow when both camps had 42 days in storage. In a replay without that gift, Westhaven still ended the day with 386 rations. Trust ended at 88, compared with 91 in the recorded run. The records cannot explain either neighbor’s motives during the earlier shortages.

## Why day 322 mattered

Shadow and Nova both picked Garden as their project but assigned themselves to Meet. We changed just the duty to Build for one or both founders. We kept all later orders, the seed and the simulation rules fixed. Only the first row describes the actual run.

| Who built on day 322 | Deaths after day 300 | Missed rations after day 300 | First 24/24 | Day 697 residents |
| --- | ---: | ---: | ---: | ---: |
| Neither, as recorded | 14 | 401 | 573 | 31 |
| Shadow only | 6 | 202 | 521 | 33 |
| Nova only | 8 | 199 | 573 | 33 |
| Both | 0 | 0 | 521 | 35 |

**The same score concealed a range of zero to 16 deaths.** We extended the original timing comparison through day 697. Each founder could keep every order or change one eligible duty on days 301–404 when Garden was selected. Shadow had 15 eligible orders and Nova had 11. The 16 × 12 grid includes the recorded run, 26 single changes and 165 pairs. All 192 paths reached 24/24. Only 21 avoided further deaths and 12 avoided missed rations entirely.

In a separate comparison, Rasputin could keep food or send eight rations to one of the two camps on six specified orders. All 729 patterns led to the same 14 deaths by day 525. Some gifts bought time. This test covers only those six opportunities and that transfer size.

These are alternatives for **one simulated world**. No new model calls were made. The founders might choose differently in response to new conditions. The cases are dependent, cannot estimate a success probability and do not rank the models.

## Check the numbers

Run this from the extracted directory with Python 3.11 or newer. It uses the standard library and works offline.

```sh
python verify.py
```

The checker verifies the ten table checksums, reconciles births and deaths against population, reconstructs the choice grids and checks the reported outcomes. For an example, select the rows where both day columns equal 322 in [the daily comparison](day_322.csv). Compare them with the rows where both are zero. The count in `missed_since_300` excludes the 34 earlier missed rations at Highridge.

| Published file | How to read it |
| --- | --- |
| [Daily measures](daily_measures.csv) | One row per camp and day, including day 0. Arrivals, departures, births, deaths and misses are cumulative. The two valley-wide columns repeat per camp. Read them once per day. |
| [Cohorts](cohorts.csv) | Matched day 300 residents at eight checkpoints, aggregated by camp. |
| [Decision context](decision_context.csv) | Selected structured fields for 313 requests. Request day can differ from application day. Blank orders never took effect. The water limit is computed. The original prompts are absent from the export. |
| [Build timing](build_timing.csv) | All 192 paths. A zero keeps the recorded duty. W, H and R mean Westhaven, Highridge and Reedbank. Losses and missed rations begin on day 301. Retention compares the original day 300 cohort with each checkpoint. |
| [Day 322](day_322.csv) | Daily outcomes for four paths, from 301 through 697. The three early deaths are excluded. |
| [First crisis](first_crisis.csv) | 1,024 gift patterns, plus 896 cases changing one of 16 Forage orders with at most two gifts. K means keep, G means gift. The ten positions alternate Rasputin and Shadow on days 159, 160, 166, 167, 173, 174, 180, 181, 187 and 188. The original three losses and all Highridge losses are separate. |
| [Health curves](health_curves.csv) | Nova’s health for days 150–210. Branch 0 is recorded. Branches 1–3 successively add a gift on day 159, a gift on 160, then Build on 161. |
| [Winter gifts](winter_gifts.csv) | Six positions for days 363, 370, 381, 388, 395 and 402. K means keep, W and H are recipients. Losses cover days 361–525. Total missed rations include earlier shortages. The same-residents flag compares identity sets internally. |
| [Gift effect](gift_effect.csv) | Observed versus Hold after changing only the exchange on day 649. |
| [Case checks](case_checks.csv) | Selected cases, including the day 138 project choice and three skipped services. Rows can overlap other tables. Do not add trial counts across files. |

## Verification boundary

Project Trinity Lab matched all 284 applied orders with accepted replies and reproduced all 16 original export files byte for byte using the saved inputs and performance records. This internal check did not repeat model inference. Public checks operate on derived tables. The game source, saves, journals, raw logs, private messages and model inputs remain private. Footnotes in the report distinguish the original internal records from the public summaries.

[Day 300 archive on GitHub](https://github.com/Ghost9353/Project-Trinity/tree/461733610b91ac020f609d32f8340e3ce07d66e0/reports/frontier/8384/origins) · [Project Trinity](https://github.com/Ghost9353/Project-Trinity)
