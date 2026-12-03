# Sources, attribution and known gaps

This file records where every fact in this repository comes from,
what each source does and does not cover, and what is knowingly
missing. Nothing here is invented: a time that is not published is
listed as `TBD` (future seasons) — or, for past races only, as a
**logical approximation clearly marked as such** (the `| Approx`
marker on the text line and `"approx": true` in the JSON; see
"Approximate race times, 1950–2020" below). A marked approximation
is a placeholder to be replaced by a real published time when one
is found, never a fact.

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

## Coverage per era (4 December 2026)

| Era | Races | Session times | Notes |
|---|---|---|---|
| 1950–2020 | 1,035 | Race only, marked approximations | No session times are published anywhere for this era. Race times are logical approximations (see below); FP/qualifying times are not attempted. |
| 2021 | 22 | 22/22 GPs, all sessions | Real times (formula1.com + timetables). One exception: Russia FP3 was cancelled (rain); only the scheduled 09:00 UTC is listed. |
| 2022 | 22 | 22/22 GPs, all sessions | Real times, including Japan (all 5 sessions) and the sprint weekends. Monaco Race: scheduled 13:00 UTC; the real (delayed) start is not precisely verified. |
| 2023 | 22 | 22/22 GPs, all sessions | Real times, including the Sprint Qualifying/Sprint weekends. |
| 2024 | 24 | 24/24 GPs | Complete, real times. |
| 2025 | 24 | 24/24 GPs | Complete, real times. |
| 2026 | 23 | 22/22 finished GPs | Abu Dhabi (6 Dec 2026) is the final round; sessions timed, result pending at the time of writing. |
| 2027 | 24 | None yet (all TBD) | Dates + sprint weekends official; times not published yet. Never approximated. |

## Real session times, 2021–2026 (December 2026)

The 2021–2026 session times were completed in December 2026 from
the official Formula 1 race hubs (formula1.com — the per-Grand-Prix
timetable and the schema.org JSON-LD data, UTC), official
timetables and formulaonehistory.com: **232 real times** applied,
plus 5 corrections of parser errors in the earlier compilation
(Russia 2021 FP1 18:30 → 08:30 UTC and Qualifying 22:00 →
12:00 UTC; Singapore 2023 FP3 09:00 → 09:30 UTC; Hungary 2024
FP1 15:00 → 11:30 UTC; Saudi Arabia 2024 FP2 13:30 → 17:00
UTC) and 7 sprint flags fixed (São Paulo 2021, Imola 2022,
Austria 2022, São Paulo 2022, Azerbaijan 2023, Austria 2023,
Belgium 2023 — all `Sprint: yes`). Imola 2022's dates were
swapped in the earlier compilation: Qualifying is 22 April
15:00 UTC and FP2 is 23 April 10:30 UTC.

Sprint format rules applied: 2021–2022 sprint weekends are FP1 +
Qualifying (Friday) and FP2 + Sprint (Saturday) — FP2 yes, FP3
no; 2023 (Shootout) weekends are FP1 + Qualifying + Sprint
Qualifying + Sprint — neither FP2 nor FP3. No session entries
were created for sessions that did not exist.

**Convention: the repository carries the SCHEDULED time.** When
the actual start differed from the schedule, the actual start is
a note, not the time. Known deviations (scheduled → actual):
- Singapore 2022 Race: 12:00 UTC → 13:05 UTC (rain delay).
- Monaco 2022 Race: 13:00 UTC scheduled; the real (delayed)
  start (~16:05 local) is not precisely verified.
- Belgium 2023 Sprint Qualifying: 10:00 UTC → 10:35 UTC;
  Sprint: 14:30 UTC → 15:05 UTC.
- Italy 2023 Race: 13:00 UTC → 15:20 local (13:20 UTC).
- São Paulo 2024 Race: 15:30 UTC → 12:47 local (15:47 UTC);
  Qualifying moved to Sunday 10:30 UTC, race brought forward
  to 15:30 UTC.
- Russia 2021 FP3: session cancelled (rain); the scheduled
  09:00 UTC is listed, with no result.
- Saudi Arabia 2024 FP2: 17:00 UTC scheduled → 17:10 UTC
  actual (10-minute delay, drain-cover checks).
- Las Vegas 2023 FP2: rescheduled to 10:30 UTC (drain-cover
  incident); Canada 2023 FP2 rescheduled to 20:30 UTC;
  Qatar 2023 Sprint Qualifying revised to 13:20 UTC.
- Austria 2023 and Belgium 2023: the formula1.com hub JSON-LD
  mislabels the Sprint as "Sprint Qualifying" — the hub data
  cannot be trusted for the 2023 SQ/Sprint distinction; the
  times here come from the official timetables instead.

All UTC conversions use the circuit's time zone at the date
(DST-aware): Mexico 2022, Spain 1990 and Australia 2023 were
checked explicitly (DST ends on race weekend in each case).

## Approximate race times, 1950–2020 (December 2026)

No session times are published anywhere for 1950–2020 (the Grand
Prix articles state results, not session clocks). Rather than
leave 1,035 races as TBD, each race carries a **logical
approximation, marked as such** (`| Approx` at the end of the
text line; `"approx": true` in the JSON). The rule:

- **Per-venue pattern**: the most common LOCAL race time for that
  circuit from the repository's own real times (2021–2026),
  converted UTC → local via the circuit's IANA time zone
  (date-aware DST). Examples: Monaco 15:00, Monza 15:00,
  Silverstone 15:00, Spa 15:00, Suzuka 14:00, Montreal 14:00,
  COTA 14:00, Singapore 20:00, Bahrain 18:00, Abu Dhabi 17:00,
  Australia 15:00, Interlagos 14:00, Hermanos Rodríguez 14:00,
  Zandvoort 15:00, Red Bull Ring 15:00. Venue renames are
  grouped (Catalunya = Barcelona-Catalunya, Monza variants,
  Österreichring/A1-Ring = Red Bull Ring, ...).
- **Default 14:00 local** for circuits with no 2021–2026 races
  (Hockenheim, Nürburgring, Kyalami, Watkins Glen, Magny-Cours,
  Brands Hatch, Estoril, ...).
- **668 races** use a venue pattern; **367** use the 14:00
  default. Total: **1,035 approximated race times**.
- Only the Race line is approximated, and only for entries that
  already exist. **No new session entries are created for
  1950–2020** (no FP/qualifying times are attempted — those are
  recoverable for under 20% of the races, against ~75–80% for
  race times; a separate research pass is hunting the real
  1950–2020 race times in the press of the day and the TV grids
  of the rights holders — TVE, Telecinco, the regional channels,
  Movistar, DAZN — and will replace the approximations as they
  are found).
- **Future seasons are never approximated**: 2027 (and later)
  stays TBD until the official timetable is published.

Spot checks of the conversion (all passed, DST-aware):
Spain 1990 Jerez 14:00 local → 13:00 UTC; Mexico 2022 14:00 →
20:00 UTC; Australia 2023 15:00 → 05:00 UTC; Spain 2019
15:10 → 13:10 UTC; Monaco 1988 15:30 → 13:30 UTC; Britain
1965 14:00 → 13:00 UTC; Spain 1980 Jarama 16:00 → 14:00 UTC;
Italy 1975 15:30 → 13:30 UTC.

## Circuit names: the official name at the time

LOCATION carries the **official name of the circuit/venue at the
time the event takes place**, not an address and not the current
name. The same place may have changed name over time; the name
is verified per era from the Wikipedia circuit articles (the
infobox name and former-names fields), never guessed. 174 Round
lines were corrected in December 2026. Examples:

- Spain (Barcelona): "Circuit de Catalunya" until 2013, then
  "Circuit de Barcelona-Catalunya".
- Netherlands (Zandvoort): "Circuit van Zandvoort" 1948–1988,
  "Circuit Park Zandvoort" 1989–2016, "Circuit Zandvoort"
  2017–2019, "CM.com Circuit Zandvoort" 2020–June 2025,
  "Mascot Circuit Zandvoort" from mid-2025.
- Italy (Monza): "Autodromo di Monza" 1928–1964 and 1975–1982,
  "Autodromo Nazionale di Monza" 1964–1974 and 1983–present.
- Japan (Suzuka): "Suzuka International Racing Course"
  (not "Suzuka Circuit").
- Italy (Imola): "Autodromo Enzo e Dino Ferrari" (Dino only
  1980–1987; Enzo e Dino from 1988).
- Brazil (Interlagos): renamed "Autódromo José Carlos Pace"
  in 1985; "Autódromo de Jacarepaguá" (Nelson Piquet from 1988).
- Argentina (Buenos Aires): "Autódromo 17 de Octubre"
  1953–1955, "Autódromo Oscar Alfredo Gálvez" after.
- United States (Watkins Glen): "Watkins Glen Grand Prix Race
  Course" until 1982 ("Watkins Glen International" only from
  1983). Japan (Aida): "TI Circuit Aida" (formerly "TI Circuit"
  before 2005).

Open items (unverified, kept as-is): Buenos Aires 1956–1960
and 1995–1998 (the year "Juan" was added to the official name
is unverified; F1 records use "Oscar Alfredo Gálvez");
Montjuïc Circuit (official name question minor).

## Official event names (sponsors) and countries

Each Round line carries `| Country: <ISO alpha-2> | Official:
<official event name>` — the official name of the event
including the sponsor when it has one, taken from the
**"Official name" field of the Wikipedia per-Grand-Prix
article infobox** (CC BY-SA), cleaned of the "Formula 1 "
prefix, the trailing year and leading Roman/ordinal numerals
("Formula 1 Aramco Gran Premio de España 2024" → "Aramco Gran
Premio de España"). 1,125 of 1,196 official names were fetched
this way; 48 fall back to the plain Grand Prix name (the
infobox had no official name — the sponsor is unverified, never
invented). 50 names were initially mis-captured (an empty
infobox field swallowed the next field); all 50 were corrected.

Country is the country of the Grand Prix (not the circuit's
country where they differ): San Marino GP → IT, Luxembourg GP
→ DE, Pacific GP → JP, Indianapolis 500 → US, 1982 Swiss GP →
CH (held at Dijon, as circuit racing was banned in Switzerland),
2026 "Bahrain Grand Prix in Malaysia" → MY.

## Known gaps (do not "fix" by inventing data)

- **Session times before 2021**: not published anywhere found
  (Wikipedia, Jolpica/Ergast, sport.db). Grands Prix before 2021
  carry the race only (date + winner + constructor); the race
  time is a marked approximation (see above) until a real time
  is found. A parallel research pass is hunting the real
  1950–2020 race times in the press of the day and the TV grids
  (partial findings saved 4 December 2026: 551 of 1,035 races
  found, 2000–2020 practically complete; 1990–1999 almost
  entirely pending).
- **FP2/FP3, 2021–2026**: resolved — all sessions now carry real
  times except Russia 2021 FP3 (cancelled; scheduled time only).
- **Japan 2022**: resolved — all 5 sessions now carry real times.
- **2027 start times**: not published yet by anyone. They will be
  added here as soon as the official timetable is published.
  Never approximated.
- **2026 Abu Dhabi result**: pending (race on 6 December 2026);
  the result will be added after the race.
- **Monaco 2022 Race real start**: the delayed start (~16:05
  local) is not precisely verified; the scheduled 13:00 UTC is
  listed.
- **Las Vegas race date**: the repository stores the race date
  in UTC (Sunday — the race starts 04:00–06:00 UTC Sunday),
  while the official calendar lists the local date (Saturday).
  Consumers that show the local date should convert from the
  UTC session time.

## Totals (4 December 2026)

- 78 season files (1950–2027), 1,196 Grands Prix.
- 1,841 session lines: 1,721 with a time (686 real published
  times + 1,035 marked approximations) and 120 TBD (all 2027:
  24 races + 96 other sessions).
- 548 KB of text; the generated JSON is ~904 KB.
