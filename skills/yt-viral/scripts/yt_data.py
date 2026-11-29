#!/usr/bin/env python3
"""
yt_data.py — data z YouTube bez API klíče (přes yt-dlp).

Podpříkazy:
  outliers   najde videa, která výrazně předběhla průměr svého kanálu
  channel    statistiky jednoho kanálu (pro audit)
  transcript stáhne titulky videa jako čistý text (pro rozbor hooku)

Příklady:
  python3 yt_data.py outliers "claude ai" "ai nástroje" --period year --limit 40
  python3 yt_data.py channel @MarekBartos --videos 40
  python3 yt_data.py transcript https://www.youtube.com/watch?v=XXXX --seconds 60

Vyžaduje yt-dlp (brew install yt-dlp  nebo  uv tool install yt-dlp).
Používá jen standardní knihovnu Pythonu.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# YouTube filtr "datum nahrání" (parametr sp)
PERIOD_SP = {
    "any": None,
    "week": "EgIIAw%3D%3D",
    "month": "EgIIBA%3D%3D",
    "year": "EgIIBQ%3D%3D",
}


def ytdlp_cmd() -> list[str]:
    if shutil.which("yt-dlp"):
        return ["yt-dlp"]
    if shutil.which("uvx"):
        return ["uvx", "yt-dlp"]
    sys.exit("Chybí yt-dlp. Nainstaluj: brew install yt-dlp  (nebo: uv tool install yt-dlp)")


def run_json(args: list[str], timeout: int = 120) -> dict:
    cmd = ytdlp_cmd() + ["--flat-playlist", "-J", "--no-warnings", "--ignore-errors"] + args
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {}
    if not out.stdout.strip():
        return {}
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {}


def search(query: str, limit: int, period: str) -> list[dict]:
    q = urllib.parse.quote_plus(query)
    url = f"https://www.youtube.com/results?search_query={q}"
    sp = PERIOD_SP.get(period)
    if sp:
        url += f"&sp={sp}"
    data = run_json([url, "--playlist-end", str(limit)])
    rows = []
    for e in data.get("entries") or []:
        if not e or not e.get("id") or not e.get("channel_id"):
            continue
        if e.get("view_count") is None:
            continue
        rows.append(
            {
                "id": e["id"],
                "title": e.get("title", ""),
                "url": f"https://www.youtube.com/watch?v={e['id']}",
                "views": int(e["view_count"]),
                "duration": e.get("duration"),
                "channel": e.get("channel") or e.get("uploader") or "",
                "channel_id": e["channel_id"],
                "query": query,
            }
        )
    return rows


def channel_videos(channel: str, n: int, shorts: bool = False) -> dict:
    """channel = @handle, UC… id nebo URL kanálu."""
    if channel.startswith("http"):
        base = channel.rstrip("/")
        base = re.sub(r"/(videos|shorts|streams|featured)$", "", base)
    elif channel.startswith("@"):
        base = f"https://www.youtube.com/{channel}"
    else:
        base = f"https://www.youtube.com/channel/{channel}"
    tab = "shorts" if shorts else "videos"
    data = run_json([f"{base}/{tab}", "--playlist-end", str(n)])
    vids = []
    for e in data.get("entries") or []:
        if e and e.get("view_count") is not None:
            vids.append(
                {
                    "id": e.get("id"),
                    "title": e.get("title", ""),
                    "views": int(e["view_count"]),
                    "duration": e.get("duration"),
                    "url": f"https://www.youtube.com/watch?v={e.get('id')}",
                }
            )
    views = [v["views"] for v in vids]
    return {
        "channel": data.get("channel") or data.get("uploader") or channel,
        "channel_id": data.get("channel_id"),
        "subscribers": data.get("channel_follower_count"),
        "videos": vids,
        "median_views": statistics.median(views) if views else None,
        "mean_views": round(statistics.mean(views)) if views else None,
    }


def fmt_int(n) -> str:
    if n is None:
        return "?"
    n = float(n)
    for unit, div in (("M", 1_000_000), ("k", 1_000)):
        if n >= div:
            return f"{n / div:.1f}{unit}".replace(".0", "")
    return str(int(n))


def fmt_dur(s) -> str:
    if not s:
        return "?"
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


# ---------------------------------------------------------------- outliers
def cmd_outliers(a) -> None:
    rows: list[dict] = []
    for q in a.queries:
        rows += search(q, a.limit, a.period)
    # dedupe
    seen, uniq = set(), []
    for r in rows:
        if r["id"] in seen:
            continue
        seen.add(r["id"])
        uniq.append(r)
    rows = uniq
    if a.shorts:
        rows = [r for r in rows if r["duration"] and r["duration"] <= 180]
    else:
        rows = [r for r in rows if r["duration"] and r["duration"] >= a.min_duration]
    if not rows:
        sys.exit("Nic nenalezeno — zkus jiné dotazy nebo --period any.")

    chan_ids = sorted({r["channel_id"] for r in rows})
    print(f"… {len(rows)} videí, {len(chan_ids)} kanálů — počítám baseline kanálů", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        stats = dict(zip(chan_ids, ex.map(lambda c: channel_videos(c, a.baseline, a.shorts), chan_ids)))

    for r in rows:
        st = stats.get(r["channel_id"]) or {}
        med = st.get("median_views")
        subs = st.get("subscribers")
        r["channel_median"] = med
        r["subscribers"] = subs
        r["outlier"] = round(r["views"] / med, 1) if med else None
        r["views_per_sub"] = round(r["views"] / subs, 2) if subs else None

    rows.sort(key=lambda r: (r["outlier"] or 0), reverse=True)
    hits = [r for r in rows if (r["outlier"] or 0) >= a.min_outlier and r["views"] >= a.min_views]

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    ascii_q = unicodedata.normalize("NFKD", "-".join(a.queries)).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_q.lower()).strip("-")[:60] or "outliers"
    json_path = out_dir / f"outliers-{slug}.json"
    md_path = out_dir / f"outliers-{slug}.md"
    json_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2))

    lines = [
        f"# Outliery: {', '.join(a.queries)}",
        "",
        f"Období: **{a.period}** · videí: {len(rows)} · kanálů: {len(chan_ids)} · "
        f"filtr: outlier ≥ {a.min_outlier}×, zhlédnutí ≥ {fmt_int(a.min_views)}",
        "",
        "Outlier = zhlédnutí videa / medián posledních videí kanálu. "
        "3× a víc = téma/balení, které zabralo nad rámec velikosti kanálu.",
        "",
        "| # | Outlier | Zhlédnutí | Medián kanálu | Odběr. | Délka | Kanál | Název |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(hits[: a.top], 1):
        lines.append(
            f"| {i} | **{r['outlier']}×** | {fmt_int(r['views'])} | {fmt_int(r['channel_median'])} | "
            f"{fmt_int(r['subscribers'])} | {fmt_dur(r['duration'])} | {md_escape(r['channel'])} | "
            f"[{md_escape(r['title'])}]({r['url']}) |"
        )
    if not hits:
        lines.append("| – | žádné video nesplnilo filtr — sniž --min-outlier | | | | | | |")
    md_path.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nUloženo: {md_path}\n         {json_path}", file=sys.stderr)


# ----------------------------------------------------------------- channel
def cmd_channel(a) -> None:
    long_ = channel_videos(a.channel, a.videos, shorts=False)
    shorts = channel_videos(a.channel, a.videos, shorts=True) if a.with_shorts else None
    vids = long_["videos"]
    med = long_["median_views"]
    for v in vids:
        v["vs_median"] = round(v["views"] / med, 2) if med else None
    ranked = sorted(vids, key=lambda v: v["views"], reverse=True)
    res = {k: long_[k] for k in ("channel", "channel_id", "subscribers", "median_views", "mean_views")}
    res["n_videos"] = len(vids)
    res["top"] = ranked[:5]
    res["bottom"] = ranked[-5:][::-1] if len(ranked) > 5 else []
    res["recent"] = vids[:10]  # záložka Videa je řazená od nejnovějších
    if med and len(vids) >= 10:
        recent_med = statistics.median([v["views"] for v in vids[:10]])
        older = [v["views"] for v in vids[10:]]
        res["recent10_median"] = recent_med
        res["older_median"] = statistics.median(older) if older else None
    if shorts:
        res["shorts_median_views"] = shorts["median_views"]
        res["shorts_count_sampled"] = len(shorts["videos"])
    print(json.dumps(res, ensure_ascii=False, indent=2))


# -------------------------------------------------------------- transcript
def vtt_to_text(vtt: str, max_seconds: float | None) -> str:
    out, last = [], None
    cur_start = 0.0
    for line in vtt.splitlines():
        m = re.match(r"(\d+):(\d+):(\d+)\.(\d+)\s+-->", line)
        if m:
            h, mi, s, _ = map(int, m.groups())
            cur_start = h * 3600 + mi * 60 + s
            continue
        if not line.strip() or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        if max_seconds is not None and cur_start > max_seconds:
            break
        clean = re.sub(r"<[^>]+>", "", line).strip()
        if clean and clean != last:
            out.append(f"[{int(cur_start) // 60}:{int(cur_start) % 60:02d}] {clean}")
            last = clean
    # sloučit opakující se rolující řádky auto-titulků
    merged, prev_text = [], ""
    for row in out:
        text = row.split("] ", 1)[1]
        if prev_text and text.startswith(prev_text):
            merged[-1] = row
        elif text not in prev_text:
            merged.append(row)
        prev_text = text
    return "\n".join(merged)


def cmd_transcript(a) -> None:
    with tempfile.TemporaryDirectory() as td:
        cmd = ytdlp_cmd() + [
            "--skip-download", "--write-subs", "--write-auto-subs",
            "--sub-langs", a.langs, "--sub-format", "vtt", "--no-warnings",
            "-o", f"{td}/%(id)s.%(ext)s", a.url,
        ]
        subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        files = sorted(Path(td).glob("*.vtt"))
        if not files:
            sys.exit("Titulky nejsou k dispozici. Alternativa: stáhnout audio a přepsat whisperem.")
        # preferuj ruční titulky před automatickými, pak pořadí jazyků
        prefs = a.langs.split(",")
        files.sort(key=lambda p: next((i for i, l in enumerate(prefs) if f".{l}" in p.name), 99))
        print(vtt_to_text(files[0].read_text(errors="ignore"), a.seconds))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    o = sub.add_parser("outliers", help="najdi virální videa k tématu")
    o.add_argument("queries", nargs="+", help="vyhledávací dotazy (2–5 variant tématu)")
    o.add_argument("--limit", type=int, default=30, help="výsledků na dotaz")
    o.add_argument("--period", choices=PERIOD_SP.keys(), default="year")
    o.add_argument("--baseline", type=int, default=30, help="kolik posledních videí kanálu brát do mediánu")
    o.add_argument("--min-duration", type=int, default=240, help="min. délka v s (filtruje shorts)")
    o.add_argument("--shorts", action="store_true", help="hledat jen shorts")
    o.add_argument("--min-outlier", type=float, default=2.0)
    o.add_argument("--min-views", type=int, default=1000)
    o.add_argument("--top", type=int, default=20)
    o.add_argument("--workers", type=int, default=4)
    o.add_argument("--out", default="kanal/research")
    o.set_defaults(func=cmd_outliers)

    c = sub.add_parser("channel", help="statistiky kanálu")
    c.add_argument("channel", help="@handle, UC… id nebo URL")
    c.add_argument("--videos", type=int, default=40)
    c.add_argument("--with-shorts", action="store_true")
    c.set_defaults(func=cmd_channel)

    t = sub.add_parser("transcript", help="titulky videa jako text")
    t.add_argument("url")
    t.add_argument("--langs", default="cs,sk,en,cs-orig,en-orig")
    t.add_argument("--seconds", type=float, default=None, help="jen prvních N sekund (hook)")
    t.set_defaults(func=cmd_transcript)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
