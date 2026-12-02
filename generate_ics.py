#!/usr/bin/env python3
"""Buat feed .ics jadwal rilis film bioskop di Indonesia dari TMDB API.

Env:
  TMDB_API_KEY  API key (v3) atau Read Access Token (v4) dari TMDB
Opsional env:
  REGION (default ID), LANGUAGE (default id-ID),
  DAYS_BACK (default 30), DAYS_AHEAD (default 365), OUT (default site/rilis-film-id.ics)
"""
import os
import sys
import json
import time
import datetime as dt
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.themoviedb.org/3"
REGION = os.environ.get("REGION", "ID")
LANGUAGE = os.environ.get("LANGUAGE", "id-ID")
DAYS_BACK = int(os.environ.get("DAYS_BACK", "30"))
DAYS_AHEAD = int(os.environ.get("DAYS_AHEAD", "365"))
OUT = os.environ.get("OUT", "site/rilis-film-id.ics")
# 2 = Theatrical (limited), 3 = Theatrical
THEATRICAL_TYPES = {2, 3}
ATTRIBUTION = "Data dari TMDB. This product uses the TMDB API but is not endorsed or certified by TMDB."


def get(path, **params):
    key = os.environ["TMDB_API_KEY"].strip()
    headers = {"accept": "application/json"}
    if len(key) > 40:  # v4 read access token (JWT)
        headers["Authorization"] = f"Bearer {key}"
    else:
        params["api_key"] = key
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # retry sederhana (termasuk 429)
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))


def discover(start, end):
    movies, page = {}, 1
    while True:
        data = get(
            "/discover/movie",
            region=REGION,
            language=LANGUAGE,
            with_release_type="2|3",
            **{"release_date.gte": start.isoformat(), "release_date.lte": end.isoformat()},
            sort_by="primary_release_date.asc",
            include_adult="false",
            page=page,
        )
        for m in data.get("results", []):
            movies[m["id"]] = m
        if page >= min(data.get("total_pages", 1), 500):
            break
        page += 1
    return list(movies.values())


def local_release_date(movie_id, start, end):
    """Tanggal rilis bioskop di REGION (bukan tanggal rilis global)."""
    data = get(f"/movie/{movie_id}/release_dates")
    dates = []
    for country in data.get("results", []):
        if country.get("iso_3166_1") != REGION:
            continue
        for rd in country.get("release_dates", []):
            if rd.get("type") in THEATRICAL_TYPES and rd.get("release_date"):
                d = dt.date.fromisoformat(rd["release_date"][:10])
                if start <= d <= end:
                    dates.append(d)
    return min(dates) if dates else None


def esc(text):
    return (
        str(text).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
        .replace("\r\n", "\\n").replace("\n", "\\n")
    )


def fold(line):
    """Lipat baris maksimal 75 octet (RFC 5545), aman untuk UTF-8."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    out, cur, size = [], "", 0
    for ch in line:
        b = len(ch.encode("utf-8"))
        limit = 75 if not out else 74
        if size + b > limit:
            out.append(cur)
            cur, size = ch, b
        else:
            cur += ch
            size += b
    out.append(cur)
    return "\r\n ".join(out)


def build_ics(events):
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//rilis-film-id//TMDB//ID",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Rilis Film Bioskop Indonesia",
        f"X-WR-CALDESC:{esc('Jadwal rilis film di bioskop Indonesia. ' + ATTRIBUTION)}",
        "X-WR-TIMEZONE:Asia/Jakarta",
        "REFRESH-INTERVAL;VALUE=DURATION:PT12H",
        "X-PUBLISHED-TTL:PT12H",
    ]
    for ev in events:
        d = ev["date"]
        desc = (ev["overview"] + "\n\n" if ev["overview"] else "") + f"{ev['url']}\n{ATTRIBUTION}"
        lines += [
            "BEGIN:VEVENT",
            f"UID:tmdb-movie-{ev['id']}-{REGION}@rilis-film-id",
            f"DTSTAMP:{now}",
            f"DTSTART;VALUE=DATE:{d:%Y%m%d}",
            f"DTEND;VALUE=DATE:{d + dt.timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{esc(ev['title'])}",
            f"DESCRIPTION:{esc(desc)}",
            f"URL:{ev['url']}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main():
    if not os.environ.get("TMDB_API_KEY"):
        sys.exit("TMDB_API_KEY belum di-set")
    today = dt.date.today()
    start, end = today - dt.timedelta(days=DAYS_BACK), today + dt.timedelta(days=DAYS_AHEAD)

    movies = discover(start, end)
    print(f"{len(movies)} film kandidat", file=sys.stderr)

    def work(m):
        d = local_release_date(m["id"], start, end)
        if not d:
            return None
        return {
            "id": m["id"],
            "date": d,
            "title": m.get("title") or m.get("original_title") or f"Film {m['id']}",
            "overview": (m.get("overview") or "").strip(),
            "url": f"https://www.themoviedb.org/movie/{m['id']}",
        }

    with ThreadPoolExecutor(max_workers=8) as ex:
        events = [e for e in ex.map(work, movies) if e]
    events.sort(key=lambda e: (e["date"], e["title"].lower()))

    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(build_ics(events))
    print(f"Tulis {len(events)} event ke {OUT}", file=sys.stderr)


if __name__ == "__main__":
    main()
