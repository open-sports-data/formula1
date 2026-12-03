# Formula 1 — open data

Grand Prix calendars, results and session times for the FIA Formula
One World Championship, **1950 to the present**, in plain text and
JSON. Public domain (**CC0 1.0 Universal**): use it as you please,
with no restrictions whatsoever — including commercial use.

This repository is part of [Open Sports Data](https://github.com/open-sports-data),
an open home for sports calendars. It powers the
[Momentum](https://sportcal.github.io/) sports-calendar app, which
adds the value on top: the day and the time in your calendar, team
calendars, history and subscriptions. The data is the raw material;
the product is what is built on it.

## Contents

- `seasons/<year>.txt` — one plain-text file per season, the source
  of truth. Human-readable, one Grand Prix block per round.
- `json/<year>.json` — the same data as JSON, generated daily by a
  GitHub Action from the text files. **Do not edit the JSON by hand.**
- `tools/txt2json.py` — the converter (Python, standard library only).
- `SOURCES.md` — where every fact comes from, per era, and the known
  gaps. `LICENSE` — the CC0 dedication.

## The text format

```text
Round 1 | Bahrain Grand Prix | Bahrain International Circuit | Sakhir | Sprint: yes
        | Country: BH | Official: Gulf Air Bahrain Grand Prix
2027-03-12 TBD | Free Practice 1
2027-03-12 TBD | Sprint Qualifying
2027-03-13 TBD | Sprint
2027-03-13 TBD | Qualifying
2027-03-14 TBD | Race

Round 12 | British Grand Prix | Silverstone Circuit | Silverstone | Sprint: no
        | Country: GB | Official: Qatar Airways British Grand Prix
2024-07-05 11:30 UTC | Free Practice 1
2024-07-05 15:00 UTC | Free Practice 2
2024-07-06 10:30 UTC | Free Practice 3
2024-07-06 14:00 UTC | Qualifying
2024-07-07 14:00 UTC | Race | Winner: Lewis Hamilton | Team: Mercedes

Round 1 | British Grand Prix | Silverstone Circuit | Silverstone | Sprint: no
        | Country: GB | Official: The Royal Automobile Club Grand Prix d'Europe Incorporating The British Grand Prix
1950-05-13 14:00 UTC | Race | Winner: Giuseppe Farina | Team: Alfa Romeo | Approx
```

- One `Round` header per Grand Prix, then one line per session.
  The header carries the country of the Grand Prix (ISO alpha-2)
  and the official event name, including the sponsor when it has
  one (from the Wikipedia per-Grand-Prix article infobox; the
  plain Grand Prix name when the infobox has none — a sponsor is
  never invented).
- The circuit is the **official name of the circuit at the time
  the race takes place** (it may have changed name over the
  years); the city is the venue's town, not an address.
- Sessions: Free Practice 1/2/3, Sprint Qualifying, Sprint,
  Qualifying, Race. Standard weekend: FP1/FP2 on Friday, FP3 and
  Qualifying on Saturday, Race on Sunday. Sprint weekend: FP1 and
  Sprint Qualifying on Friday, Sprint and Qualifying on Saturday.
  2021–2022 sprint weekends: FP1 + Qualifying on Friday, FP2 +
  Sprint on Saturday (no FP3). 2023 sprint weekends: FP1 +
  Qualifying + Sprint Qualifying + Sprint (no FP2/FP3).
- All times are **UTC**. A session whose time is not published yet
  (future season) is listed as `TBD` — a future time is never
  invented or approximated.
- A past race whose time was never published carries a **logical
  approximation, marked `| Approx`** (1950–2020 races only): the
  per-venue pattern from the real times of later years at the
  same circuit, or 14:00 local time by default. See `SOURCES.md`
  for the method. An approximation is a placeholder, to be
  replaced by a real published time when one is found.
- Finished races carry the result on the Race line
  (`Winner: … | Team: …`).

## The JSON

One file per season, e.g.
`https://raw.githubusercontent.com/open-sports-data/formula1/main/json/2027.json`:

```json
{
  "competition": "Formula 1",
  "season": 2027,
  "license": "CC0-1.0",
  "rounds": [
    {
      "round": 1,
      "grand_prix": "Bahrain Grand Prix",
      "circuit": "Bahrain International Circuit",
      "location": "Sakhir",
      "country": "BH",
      "official_name": "Gulf Air Bahrain Grand Prix",
      "sprint": true,
      "sessions": [
        {"session": "FP1", "display": "Free Practice 1",
         "date": "2027-03-12", "time": null},
        {"session": "RACE", "display": "Race",
         "date": "2027-03-14", "time": null}
      ],
      "result": null
    }
  ]
}
```

An approximated session time (1950–2020 races only) carries
`"approx": true` after `"time"`.

## Coverage

| Era | Races | Session times |
|---|---|---|
| 1950–2020 | 1,035 races, dates + winners + constructors | Race only: marked logical approximations (no published times anywhere); FP/qualifying not attempted |
| 2021–2023 | 22 + 22 + 22 | All Grands Prix, all sessions (real times) |
| 2024–2025 | 24 + 24 | All Grands Prix (real times) |
| 2026 | 23 (22 finished + Abu Dhabi) | All finished Grands Prix (real times) |
| 2027 | 24 (10 sprints) | Dates only — times TBD |

See `SOURCES.md` for the full per-era coverage, the
approximation method, the scheduled-vs-actual convention and
the list of known gaps.

## Sources and license

The data in this repository is dedicated to the public domain
(CC0 1.0). Race dates, results and session times were compiled from
Wikipedia Grand Prix articles (**CC BY-SA 4.0**, attributed in
`SOURCES.md`); the 2027 calendar dates and sprint weekends come
from the official FIA/F1 calendar, cross-checked against Wikipedia.
See `SOURCES.md` for the full attribution and for what each source
does and does not cover.

## Contributing

- To fix or add data, edit the `seasons/<year>.txt` file and open a
  pull request. Every fact needs a public source (official calendar,
  Wikipedia article): state it in the pull request.
- Never edit the `json/` files: they are regenerated daily.
- Never invent a time. If a session time is not published, list the
  session as `TBD` (future) or leave it out (past, with the gap
  noted in `SOURCES.md`). The one exception: a **past race** may
  carry a logical approximation, but only marked `| Approx` (see
  `SOURCES.md` for the method) and never for a future season.
