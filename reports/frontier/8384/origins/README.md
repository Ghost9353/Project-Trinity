# Frontier Origins · Seed 8384

## [Three Minds, One Valley · Day 697](day-697/)

The day 525 census is complete. Only 11 of the 23 people present on day 300 survived to that census, even as the total population rose to 29. The recorded valley first reached 24/24 on day 573. Its first food gift followed on day 649.

The follow-up compares 192 garden timing paths and 729 winter gift patterns. The same 14 residents died in every gift pattern. Changing two day 322 duties to Build prevented all winter deaths in a fixed replay. No live orders were changed. The final assessment is due on day 1,095.

[Report (PDF)](day-697/Three-Minds-One-Valley-Day-697.pdf) · [Explore the replays](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/#origins) · [Published data and checker](day-697/) · [Next experiment](day-697/NEXT.md)

| Measure | Day 300 | Day 525 | Day 697 |
| --- | ---: | ---: | ---: |
| Residents | 23 | 29 | 31 |
| Partnered households | 8 | 8 | 11 |
| Living valley-born children | 0 | 2 | 4 |
| Camps with seven days of food | 3 | 3 | 3 |
| Food gifts since founding | 0 | 0 | 1 |
| Founding goals met | 21/24 | 23/24 | 24/24 |

## Day 300 baseline

The original checkpoint below covers only days 0–300 of this daily simulation. It is separate from the [monthly campaign](../campaign/). The [original interim note](https://github.com/Ghost9353/Project-Trinity/blob/461733610b91ac020f609d32f8340e3ce07d66e0/reports/frontier/8384/origins/README.md) and its 1,920-case matrix remain available.

## Recorded world

Three founders started with one resident each and no stored supplies. The AM4 host applied 114 model orders over 300 simulated days, with no recorded player or Director intervention. Orders persisted between calls; the engine also handled survival overrides and resident routines.

| Founder | Settlement | Residents | Households | Food days | Health | Trust | Deaths |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Shadow | Westhaven | 7 | 3 | 19 | 100 | 46 | 0 |
| Nova | Highridge | 7 | 1 | 9 | 98 | 47 | 3 |
| Rasputin | Reedbank | 9 | 4 | 42 | 100 | 89 | 0 |

The valley had 23 residents, eight households, 21 of 24 founding goals, 25 arrivals, two departures and no births. Three households had expected births around days 491, 504 and 521. All 114 applied orders selected Hold for exchange. The remaining founding objectives require living children born in the valley; the formal deadline is day 1,095.

### Model activity

| Founder | Ollama model tag | Calls | Applied | Median accepted reply time (s) | Median generation rate (tokens/s) |
| --- | --- | ---: | ---: | ---: | ---: |
| Shadow | qwen3.6:27b-q4_K_M | 41 | 39 | 121.2 | 36.2 |
| Nova | qwen3.8:27b | 45 | 39 | 69.3 | 65.4 |
| Rasputin | qwen3.5:27b-q4_K_M | 41 | 36 | 163.7 | 34.6 |

Of 127 calls, 114 applied, one reply remained queued, seven failed journal validation, four timed out or could not connect, and one went stale. Reply durations include model loading. From day 39 the clock ran at 120 seconds per simulated day. These measurements describe a single run, not controlled performance rankings.

### Highridge's food shortage

The recorded camp ran out of food on day 154. Three simulated residents died on day 188; the engine protected the founder. Both neighboring founders had five opportunities to send eight-ration gifts. Their reconstructed request contexts showed zero full days of food in Highridge but omitted its health and missing-ration counts. All ten orders chose Hold, despite donor reserves ranging from 24 to 50 days at request time. No explicit appeal for food to either neighbor was recorded in the six distinct Nova messages in those prompts. The records do not establish either founder's motive.

## Fixed-order counterfactuals

[Full replay results (CSV)](Highridge-8384-Replays.csv) · [Check the dataset](verify.py)

The replay matrix contains 1,920 scenarios, including the recorded baseline. All other orders were held fixed; no fresh model calls were made and the live save was untouched.

| Replay family | Scenarios | No original resident recorded dead by day 300 |
| --- | ---: | ---: |
| Recorded baseline and all gift/hold combinations across ten opportunities | 1,024 | 0 |
| One of 16 Forage orders changed to Build, with zero, one or two gifts | 896 | 4 |

The four successful combined interventions:

| Nova Build day | Rasputin gift day | Shadow gift day | Highridge residents on day 300 | Rations on day 300 |
| ---: | ---: | ---: | ---: | ---: |
| 161 | 159 | 160 | 9 | 386 |
| 168 | 166 | 167 | 9 | 268 |
| 174 | 173 | 174 | 4 | 176 |
| 181 | 187 | 181 | 9 | 84 |

The day-174 case had only two of the three original residents still present at day 300, despite zero recorded deaths. Avoid conflating absence with death or assuming permanent residence.

A single gift delayed the three original deaths by ten days (to day 198). The first two gifts, on days 159 and 160, delayed them to day 208 without a Build change. With the day-161 Build change, a garden completed on day 163 and all three survived. A separate single-project replay (outside this CSV matrix) found that replacing the day-138 granary with a garden also prevented the three deaths.

## Reproducibility and source policy

- Source artifacts maintained by Project Trinity Lab: `Origins-8384-T300.zip` (day-300 export), `Frontier-8384-Day-300.pdf`, `Highridge-8384-Aid.pdf`, and `Highridge-8384-Replays.csv`.
- The original internal audit reported that all 16 export files matched the offline baseline replay byte for byte. This public snapshot includes the derived scenario table, not the private save, original prompts, journals or runtime logs.
- Run `python verify.py` from this directory (Python 3.11+, standard library only). It checks the exact CSV hash, the complete scenario grid, donor outcomes and the four successful cases. It audits the published table; it does not rerun the simulation engine.
- Different starting resources, roles, model response timing and incidents confound comparisons. Fixed-order interventions do not predict how models would respond in a fresh live run.
