# Frontier · Six years in the River valley

**When did Shadow lose the chance to tie?** In this campaign the last possible start was October of Year 5. The decisive constraint was time. Westhaven could feed everyone, but fifteen construction and research projects still stood between the town and a perfect score.

[Watch the six-year documentary](https://youtu.be/_1YrSh6rlgY) · [Explore the six years](https://project-trinity-lab.enthusiasticherring32.chatgpt.site/#campaign) · [Original Year 1 study](../) · [Project Trinity](../../../../)

## Recorded results

One continuous simulation ran for 2,190 days. Each month each governor selected a project and a contact. All 216 contacts were trades. The towns kept their residents, supplies, improvements and trust from one year to the next.

| Year | Shadow · Westhaven | Nova · Highridge | Rasputin · Reedbank |
| --- | ---: | ---: | ---: |
| 1 | 245 | **300** | 271 |
| 2 | 313 | **389** | 334 |
| 3 | 421 | **442** | 409 |
| 4 | 439 | **520** | 440 |
| 5 | 479 | **553** | 515 |
| 6 | 479 | **586** | **586** |

**Nova** finished the first five years alone in first place. In May of Year 6, Highridge reached the maximum of 586. Illness cut the score to 578 in June. A July feast restored morale.

**Rasputin** entered Year 6 down 38 points. Reedbank had 12 fewer residents than Highridge (36 points) and six fewer housing spaces (two points). In the final year, research added eight points, a farm added five, two housing projects added four and 18 new residents added 54. Those 71 points brought Reedbank level in September. Both towns held 586 through December.

**Shadow** passed Rasputin in Year 3, then fell one point behind in Year 4. Shadow chose Harvest 52 times in 72 months, including the final 18 in succession. Westhaven reached its housing limit of 84 in October of Year 5. Over Year 6, food grew from 1,640 to 1,755 and the score stayed at 479. Every outgoing trade went to Highridge. Both neighbors also traded with Westhaven.

## What the score rewards

Each resident earns three points. A town also earns its morale, five per farm, eight per research level, four per palisade and one per three housing spaces. Each three units of food or wood earn one point up to 20 for food and 15 for wood. A reserve can still matter if supplies run short.

In Year 6 the maximum is 270 for residents, 100 for morale, 55 for farms, 80 for research, 16 for palisades, 30 for housing, 20 for food and 15 for wood. A total of 586 leaves no scoring category to improve.

## If Shadow had changed course

These are fixed replays. Only Shadow’s projects change. Weather, setbacks, all trades and the other two towns’ projects stay as recorded. No model was asked for a new decision.

| Scenario | Final score | Food left |
| --- | ---: | ---: |
| Recorded | 479 | 1,755 |
| Replace January’s Harvest with Homes in Year 6 | 499 | 1,695 |
| Use the listed alternative whenever legal in Year 6 | 555 | 1,659 |
| Best attainable from January of Year 6 | 574 | 1,623 |
| Best attainable from December of Year 5 | 578 | 1,631 |
| Best attainable from November of Year 5 | 582 | 1,639 |
| Best attainable from October of Year 5 | 586 | 1,647 |

The repetition rule required an alternative for Shadow each month of Year 6. The record contains eight Research entries, three Homes and one Logging. In the alternative replay, a project blocked by a limit leaves the original Harvest in place. These entries document options, without establishing intent.

**Why the October cutoff holds.** At the end of September, Westhaven had 82 residents and room for 84. Grant the remaining two arrivals for free. With morale and both resource scores already at their limits, the remaining gains require one Homes project worth up to 20 points after growth, seven Research worth eight each, three Farm worth five each, and four Palisade worth four each. One project fits in each month. Even taking the largest gains first, twelve turns yield at most 574. The checker reaches that bound legally with Homes, seven Research, three Farm and one Palisade. Move three Research projects into October through December of Year 5 and the freed turns fit the last three palisades.

## Verify the replay

Download this directory, keep its files together and use Python 3.10 or newer. No dependencies or network access are required.

```sh
python verify.py
```

- [months.csv](months.csv) includes three opening rows at month zero, followed by 216 recorded project and trade decisions with their month-end states. The alternative column covers only Shadow in Year 6.
- [events.csv](events.csv) records each annual seed, day within the year, food yield adjustment and any local setback. The first seed is 8384. The replay consumes the saved events directly.
- [standings.csv](standings.csv) contains all 18 year-end records, with shared first place in Year 6.
- [verify.py](verify.py) reconstructs the recorded states, checks ranks and scores, and tests each scenario and upper bound. It handles the trade and supply conditions of this campaign.

The six-year export uses rules version 2. Its first year matches the original published town states. Annual limits on housing, farms and research rise over time. One continuing world cannot establish learning, motives, model superiority or hardware speed. To test planning, compare fresh decisions on identical states with and without an explicit display of the next project’s score gain.

The public files omit prompts, messages, free-text explanations, private saves and machine information.
