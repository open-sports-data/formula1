# Sources, attribution and known gaps

This file records where every fact in this repository comes from,
what each source does and does not cover, and what is knowingly
missing. Nothing here is invented: a time that is not published is
listed as `TBD` (future) or left out (past).

## License of this compilation

The compilation in this repository (the season files and the
generated JSON) is dedicated to the public domain under
**CC0 1.0 Universal** (see `LICENSE`). Anyone may copy, modify and
use it, including commercially, with no restrictions.

## Primary source: Wikipedia (CC BY-SA 4.0)

Race dates, circuits, results and session times were compiled from
the English Wikipedia:

- Season articles (e.g. `2027 Formula One World Championship`):
  the calendar table (Grand Prix, circuit, race date).
- Per-Grand-Prix articles (e.g. `2024 British Grand Prix`): the
  session times stated in the prose, with their UTC offset, and the
  race winner and constructor.

Attribution, as required by CC BY-SA 4.0: *“Formula 1 Grand Prix
calendars, results and session times compiled from Wikipedia
(en.wikipedia.org), licensed under CC BY-SA 4.0.”* If you reuse
this data, keep that attribution and share adaptations under the
same license for the Wikipedia-derived parts; the CC0 dedication
above applies to this compilation as a whole.

## Official FIA / Formula 1 calendar (verification)

The 2027 race dates and sprint weekends come from the official
2027 FIA Formula One World Championship calendar, announced on
16 September 2026 (24 Grands Prix in 22 countries, 10 Sprint
events: Bahrain, Australia, Japan, Canada, Monaco, Britain,
Italy, São Paulo, Qatar, Abu Dhabi). The dates were cross-checked
against the Wikipedia season article and against the McLaren,
Mercedes and PlanetF1 publications of the same calendar — all
agree. Formula 1's own site is standard copyright; it is used here
only as a cross-check of public facts (calendar dates), not as a
source of redistributed content. Start times for 2027 are not
published yet by anyone: every 2027 session is TBD.

## Format reference: sport.db formula1.db (CC0)

The plain-text, one-file-per-season format follows the model of
Gerald Bauer's `opensport/formula1.db` (public domain, 2013 data
only): human-readable text fixtures compiled into structured data.
That repository is a format reference only — its data ends in 2013
and is not used here.

## Deliberately NOT used: Jolpica / Ergast

The Jolpica F1 API (Ergast-compatible, `api.jolpi.ca`) was
checked and is **not** a source for this repository, for two
reasons:

1. **License**: its data is under **CC BY-NC-SA 4.0**
   (non-commercial). A non-commercial license does not meet this
   project's rule (free now, commercial use allowed later).
2. **Coverage**: it has race results, qualifying results, sprint
   results, lap times and pit stops — but **no practice-session
   start times** (no FP1/FP2/FP3 schedule). It cannot fill the
   session-times gap.

Jolpica was used only to cross-check race winners and dates for
the history (verification, not redistribution).

## Coverage per era

| Era | Races | Session times | Notes |
|---|---|---|---|
| 1950–2020 | 1,035 | None | No session times are published anywhere for this era. Grand Prix articles state results, not session clocks. |
| 2021 | 22 | 14/22 GPs | Missing: Monaco, France, Styria, Austria, Hungary, São Paulo, Qatar, Saudi Arabia. |
| 2022 | 22 | 9/22 GPs | Missing incl. Japan (no session times at all), Australia, Azerbaijan, Austria, France, Belgium, Netherlands, Italy, Singapore, USA, Mexico, São Paulo, Abu Dhabi. |
| 2023 | 22 | 18/22 GPs | Missing: Bahrain, Saudi Arabia, Australia, Azerbaijan. |
| 2024 | 24 | 24/24 GPs | Complete. |
| 2025 | 24 | 24/24 GPs | Complete. |
| 2026 | 23 | 22/22 finished GPs | Abu Dhabi (6 Dec 2026) is the final round; sessions timed, result pending at the time of writing. |
| 2027 | 24 | None yet (all TBD) | Dates + sprint weekends official; times not published yet. |

Note on 2021: an earlier internal note said 15/22 Grands Prix
with sessions; the compiled feed contains 14/22. The feed is
authoritative.

## Known gaps (do not "fix" by inventing data)

- **Session times before 2021**: not published anywhere found
  (Wikipedia, Jolpica/Ergast, sport.db). Grands Prix before 2021
  carry the race only (date + winner + constructor).
- **FP2/FP3, 2021–2026**: missing for many Grands Prix (47 of the
  111 Grands Prix with sessions have no FP2 time, 53 have no FP3).
  The source states FP1, qualifying and the race, and the sprint
  sessions on sprint weekends; FP2/FP3 are usually not stated.
- **Japan 2022**: no session times at all (the article states no
  UTC offset for any session).
- **2027 start times**: not published yet by anyone. They will be
  added here as soon as the official timetable is published.
- **2026 Abu Dhabi result**: pending (race on 6 December 2026);
  the result will be added after the race.

## Totals (3 December 2026)

- 78 season files (1950–2027), 1,196 Grands Prix.
- 457 timed sessions (452 from history 2021–2026 + 5 Abu Dhabi
  2026); 1,196 TBD session lines (1,100 race lines without a
  published time + 96 other 2027 sessions).
- 340 KB of text; the generated JSON is ~700 KB.
