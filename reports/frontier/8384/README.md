# Frontier · River valley · Seed 8384

[Continue to Years 1–6](campaign/) for the full campaign, its 216 decisions and the fixed replays. This original report covers Year 1.

Shadow finished with 442 food and the lowest score. [Watch the match recap](https://youtu.be/dZoIYPwukJ0) to see where Nova pulled ahead.

In this Project Trinity match, a town gets one point per three units of food, up to 20 points. **All three towns passed the 60-food cap.** Shadow picked Harvest in every month from July through December. Nova expanded housing in March, finished with six more residents than Shadow and completed five research levels. That earned Nova 18 extra points for residents and 40 extra points for research.

| Place | Governor | Town | Residents | Food | Research levels | Score |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Nova | Highridge | 36 | 315 | 5 | 300 |
| 2 | Rasputin | Reedbank | 30 | 182 | 2 | 271 |
| 3 | Shadow | Westhaven | 30 | 442 | 0 | 245 |

Nova took a one-point lead over Shadow in March, 222 to 221. Nova finished 29 points ahead of Rasputin. To check the margin, compare the resident points (+18), research (+24), housing (+2) and farms (−15). The remaining categories were tied.

## Check the record

Use Python 3.10 or newer in this directory. The script uses only the standard library and works offline.

```sh
python verify.py
```

[Orders](orders.csv) records the three project choices and trading partners each month. [Town states](states.csv) starts at day zero and continues through day 365. [Standings](standings.csv) breaks the final points into five categories. Development includes five points per farm, eight per research level, four per palisade and one per three housing spaces. Residents count for three each. Morale counts directly. Food and wood points cap at 20 and 15.

The checker replays this trade-only match using its fixed weather and three local setbacks, then compares all 39 town records and the final scores with the export. The app used the Frontier results v1 format and rules version 1. This small checker covers this scenario. It contains no application source, model calls, user conversations, model prompts or machine logs.

## A separate what-if

Keep the same trades, weather and other orders. If Rasputin builds homes in July and August in place of the recorded Farm and Logging choices, Reedbank finishes with 306 points. That changes the winner in a **fixed replay**. The actual match still belongs to Nova. New decisions from other governors could change the outcome of a rematch.

## A workload for the next test

```sh
python verify.py --write-workload frontier-inputs.jsonl
```

This creates 36 new input records from the public start-of-month states, weather, available projects and trade relationships. Each record starts with all three towns as they stood before that month’s decisions, plus the active governor’s available projects and trust levels. No saved reply appears in these inputs. The file can drive controlled comparisons using the same input on different machines. These reconstructed inputs differ from the original private prompts.

One simulated year cannot establish learning, model superiority, elapsed runtime or hardware speed. Those questions need separate experiments. See [the timing study](../../001/) and [the project](../../../).
