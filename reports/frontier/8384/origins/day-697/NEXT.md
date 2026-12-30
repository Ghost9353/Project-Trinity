# What should the founders see before winter?

**Project Trinity Lab · Frontier Origins · Planned follow-up as of day 697**

The 192 replays showed that a full score can hide substantial losses. They did not test whether any model would change its mind. Our next question is whether a factual estimate of winter food production changes the work order a founder issues.

## Keep the recorded valley running

The original world stays unchanged. The next winter spans days 700–789. Take the next census on day 790 and follow the same run through its formal assessment on day 1,095.

Highridge starts this review with four gardens, nine residents and 386 rations. Under normal winter conditions each garden produces one ration per day. The five-ration daily gap before foraging, storage use, damage and population changes is a warning sign. It does not predict a famine.

The main outcome is the number of winter deaths across all three settlements. Also report each camp’s missed rations, days short, retention of its opening residents, births, departures, gardens and gifts. Separate food gifts received immediately after a day of missed rations from all food gifts. Count zero full days in storage separately from actual missed meals. Compare days 335–424 with days 700–789 and show the official score alongside those results.

### Local observation tool

The lab can check an original unaltered 8384 export from day 697 or later using Python 3.11 or newer. Keep that export private. From the public data folder, pass the local path to the ZIP.

```sh
python observe.py /path/to/export.zip
```

The script reads the ZIP in place, compares the historical census and resource fields through day 697 with the published tables, and prints aggregate JSON. It neither writes to the archive nor connects to a network. It marks incomplete windows as partial or pending. The last window overlaps the next winter. The day 1,095 verdict stays null until the game records it. The historical check covers selected fields and cannot authenticate an entire save.

## Separate experiment with fresh model decisions

**Status remains planned.** Run in isolation. Never feed the trial orders into the original world.

1. Start with the two pre-decision snapshots from days 320 and 321 that led to the day 322 orders. Use these as a pilot to check the procedure. They were selected after seeing the outcome.
2. In each snapshot hold the founder role, available actions, food, population, prior history, context length limit, generation settings and inference budget constant. Use separate sessions. The control receives the normal information. The treatment adds one line giving normal winter production from existing gardens, current daily consumption and the difference before stored food and foraging. Give no recommendation.
3. Rotate each of the three models through each snapshot. Use five matched decoding seeds per model and snapshot. Alternate which condition is shown first and reverse the starting order for the other snapshot. This gives 30 matched pairs and 60 attempted calls. Record model digests, settings and timeouts. Disable retries. If seeding is unavailable, report the limitation.
4. Count a primary success only when the first returned order is valid and selects both Garden and Build. Include failures in the denominator and also give the valid-only comparison. Report transitions in both directions, unchanged pairs and failures by condition. Track actual construction separately because survival overrides can interrupt an order.
5. Treat the pilot as a feasibility check. Before any wider claim, freeze a new set of unseen worlds using a rule that selects pre-winter states without looking at future choices or deaths. Repeat the paired test by world. For a separate outcome test, let the models respond to evolving conditions and compare deaths and missed rations over the full winter.

The pilot changes one information field. Keep named senders, visible neighbor health and direct requests for food for separate cooperation tests. This preserves the distinction between noticing a local shortage and choosing to help another camp.
