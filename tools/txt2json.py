#!/usr/bin/env python3
"""Convert the plain-text season files (seasons/<year>.txt) to JSON
(json/<year>.json). Used by the daily GitHub Action and by Momentum's
sync. Only the standard library is used.

Text format (see README.md):
  Round <n> | <Grand Prix> | <Circuit> | <City, Country> | Sprint: yes|no
            | Country: <ISO alpha-2> | Official: <official event name>
  YYYY-MM-DD HH:MM UTC | <Session display> [| Winner: <driver> | Team: <team>]
  YYYY-MM-DD TBD | <Session display> [| Winner: ... | Team: ...]
  YYYY-MM-DD HH:MM UTC | <Session display> [...] | Approx
            (logical approximation of the time, marked as such — see
            SOURCES.md; only Race lines carry it, 1950-2020)

JSON per season:
  {"competition": "Formula 1", "season": <year>, "license": "CC0-1.0",
   "rounds": [{"round": n, "grand_prix": ..., "circuit": ...,
     "location": ..., "sprint": bool, "country": "ES",
     "official_name": "Aramco Gran Premio de España",
     "sessions": [{"session": "FP1", "display": "Free Practice 1",
       "date": "YYYY-MM-DD", "time": "HH:MM"|null}, ...],
     "result": {"winner": ..., "team": ...}|null}]}

Usage: python3 tools/txt2json.py [--seasons-dir seasons] [--out-dir json]
"""
import argparse
import json
import os
import re
import sys

DISPLAY_TO_KIND = {
    "Free Practice 1": "FP1", "Free Practice 2": "FP2",
    "Free Practice 3": "FP3", "Sprint Qualifying": "SQ",
    "Sprint": "SPRINT", "Qualifying": "Q", "Race": "RACE",
}


def parse_season(path, year):
    rounds = []
    cur = None
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("Round "):
                parts = [p.strip() for p in line.split("|")]
                n = int(parts[0].split()[1])
                gp = parts[1]
                circuit = parts[2]
                # The parts after the circuit are labelled
                # ("Sprint: yes|no", "Country: XX", "Official: ...")
                # except the city, which is the first unlabelled part.
                # Parse by label, not by position, so the header works
                # with any number of parts (5-part legacy format and
                # 7-part format with Country:/Official: alike).
                location, sprint = "", "no"
                country, official = "", gp
                for p in parts[3:]:
                    if p.startswith("Sprint:"):
                        sprint = p[len("Sprint:"):].strip()
                    elif p.startswith("Country:"):
                        country = p[len("Country:"):].strip()
                    elif p.startswith("Official:"):
                        official = p[len("Official:"):].strip()
                    elif not location:
                        location = p
                cur = {"round": n, "grand_prix": gp, "circuit": circuit,
                       "location": location,
                       "sprint": sprint.strip().lower().endswith("yes"),
                       "sessions": [], "result": None,
                       "country": country, "official_name": official}
                rounds.append(cur)
                continue
            m = re.match(r"^(\d{4}-\d{2}-\d{2}) "
                         r"(?:(\d{2}:\d{2}) UTC|TBD) \| (.+)$", line)
            if not m:
                raise ValueError(f"{path}: cannot parse line: {line!r}")
            date, time, rest = m.group(1), m.group(2), m.group(3)
            fields = [f.strip() for f in rest.split("|")]
            display = fields[0]
            kind = DISPLAY_TO_KIND.get(display)
            if kind is None:
                raise ValueError(f"{path}: unknown session {display!r}")
            session = {"session": kind, "display": display,
                       "date": date, "time": time}
            # "| Approx" trailing marker: a logical approximation of
            # the time (1950-2020 races), not a published time.
            if "Approx" in fields:
                session["approx"] = True
            cur["sessions"].append(session)
            if kind == "RACE" and len(fields) > 1:
                wm = re.match(r"Winner:\s*(.+)$", fields[1])
                tm = (re.match(r"Team:\s*(.+)$", fields[2])
                      if len(fields) > 2 else None)
                if wm and tm:
                    cur["result"] = {"winner": wm.group(1).strip(),
                                     "team": tm.group(1).strip()}
    for r in rounds:
        kinds = [s["session"] for s in r["sessions"]]
        if kinds.count("RACE") != 1:
            raise ValueError(f"{path}: round {r['round']} has "
                             f"{kinds.count('RACE')} race lines")
    return {"competition": "Formula 1", "season": year,
            "license": "CC0-1.0", "rounds": rounds}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seasons-dir", default="seasons")
    ap.add_argument("--out-dir", default="json")
    args = ap.parse_args()
    base = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.dirname(base)  # tools/ -> repository root
    sdir = (args.seasons_dir if os.path.isabs(args.seasons_dir)
            else os.path.join(repo, args.seasons_dir))
    odir = (args.out_dir if os.path.isabs(args.out_dir)
            else os.path.join(repo, args.out_dir))
    os.makedirs(odir, exist_ok=True)
    total_rounds = total_sessions = 0
    for name in sorted(os.listdir(sdir)):
        if not name.endswith(".txt"):
            continue
        year = int(name[:-4])
        data = parse_season(os.path.join(sdir, name), year)
        out = os.path.join(odir, f"{year}.json")
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        total_rounds += len(data["rounds"])
        total_sessions += sum(len(r["sessions"]) for r in data["rounds"])
        print(f"{year}: {len(data['rounds'])} rounds -> {out}")
    print(f"OK: {total_rounds} rounds, {total_sessions} sessions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
