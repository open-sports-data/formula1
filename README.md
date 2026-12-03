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
2027-03-12 TBD | Free Practice 1
2027-03-12 TBD | Sprint Qualifying
2027-03-13 TBD | Sprint
2027-03-13 TBD | Qualifying
2027-03-14 TBD | Race

Round 12 | British Grand Prix | Silverstone Circuit | Silverstone | Sprint: no
2024-07-05 11:30 UTC | Free Practice 1
2024-07-05 15:00 UTC | Free Practice 2
2024-07-06 10:30 UTC | Free Practice 3
2024-07-06 14:00 UTC | Qualifying
2024-07-07 14:00 UTC | Race | Winner: Lewis Hamilton | Team: Mercedes
```

- One `Round` header per Grand Prix, then one line per session.
- Sessions: Free Practice 1/2/3, Sprint Qualifying, Sprint,
  Qualifying, Race. Standard weekend: FP1/FP2 on Friday, FP3 and
  Qualifying on Saturday, Race on Sunday. Sprint weekend: FP1 and
  Sprint Qualifying on Friday, Sprint and Qualifying on Saturday.
- All times are **UTC**. A session whose time is not published yet
  (future season) or was never published (old seasons) is listed
  as `TBD` — a time is never invented.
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

## Coverage

| Era | Races | Session times |
|---|---|---|
| 1950–2020 | 1,035 races, dates + winners + constructors | None published anywhere (known gap) |
| 2021 | 22 | 14/22 Grands Prix |
| 2022 | 22 | 9/22 (Japan: none) |
| 2023 | 22 | 18/22 |
| 2024–2025 | 24 + 24 | All Grands Prix |
| 2026 | 23 (22 finished + Abu Dhabi) | All finished Grands Prix |
| 2027 | 24 (10 sprints) | Dates only — times TBD |

FP2/FP3 times are missing for many 2021–2026 Grands Prix (47 of
the 111 Grands Prix with sessions have no FP2, 53 have no FP3):
the source does not state them. See `SOURCES.md` for the full
per-era coverage and the list of known gaps.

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
  noted in `SOURCES.md`).
