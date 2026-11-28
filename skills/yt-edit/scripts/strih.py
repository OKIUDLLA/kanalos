#!/usr/bin/env python3
"""
strih.py — podklady pro střih z hrubého záznamu.

  prepis  VIDEO [--lang cs] [--model small]   → přepis se slovními časy, pauzami a vatou
  render  VIDEO KEEP.csv [-o out.mp4]         → hrubý střih: slepí ponechané úseky

Přepis (potřebuje faster-whisper):
  uv run --with faster-whisper python strih.py prepis natacka.mp4 --lang cs
Render (potřebuje jen ffmpeg):
  python3 strih.py render natacka.mp4 kanal/videa/slug/keep.csv -o hruby-strih.mp4

KEEP.csv: řádky "start,end[,poznámka]" v sekundách nebo mm:ss(.s)
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

FILLERS = {"ehm", "hm", "hmm", "eee", "ééé", "eh", "em", "mhm", "öö", "no"}


def need(binary: str) -> None:
    if not shutil.which(binary):
        sys.exit(f"Chybí {binary}. Nainstaluj: brew install {binary}")


def ts(sec: float) -> str:
    m, s = divmod(sec, 60)
    return f"{int(m):02d}:{s:04.1f}"


def parse_t(v: str) -> float:
    v = v.strip()
    if ":" in v:
        parts = [float(p) for p in v.split(":")]
        sec = 0.0
        for p in parts:
            sec = sec * 60 + p
        return sec
    return float(v)


def cmd_prepis(a) -> None:
    need("ffmpeg")
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("Spusť přes: uv run --with faster-whisper python strih.py prepis …")

    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", a.video, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True, check=True,
    ).stdout
    audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    print(f"… audio {len(audio) / 16000:.0f} s, přepisuji modelem {a.model}", file=sys.stderr)

    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True, beam_size=5)

    words, segments = [], []
    for s in segs:
        segments.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()})
        for w in s.words or []:
            words.append({"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip()})

    out = Path(a.out or Path(a.video).with_suffix(""))
    out.mkdir(parents=True, exist_ok=True)
    (out / "prepis.json").write_text(json.dumps({"segments": segments, "words": words}, ensure_ascii=False, indent=1))

    # čitelný přepis: věty + pauzy + vata
    lines, prev_end = [], 0.0
    for s in segments:
        gap = s["start"] - prev_end
        if gap >= a.pause:
            lines.append(f"            ⏸ pauza {gap:.1f} s")
        seg_words = [w for w in words if s["start"] <= w["start"] < s["end"] + 0.01]
        fillers = [w["word"] for w in seg_words if re.sub(r"\W", "", w["word"].lower()) in FILLERS]
        flag = f"   ⚠ vata: {', '.join(fillers)}" if fillers else ""
        lines.append(f"[{ts(s['start'])}–{ts(s['end'])}] {s['text']}{flag}")
        prev_end = s["end"]
    (out / "prepis.txt").write_text("\n".join(lines) + "\n")

    # SRT
    srt = []
    for i, s in enumerate(segments, 1):
        def srt_t(x):
            h, r = divmod(x, 3600); m, sec = divmod(r, 60)
            return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int((sec % 1) * 1000):03d}"
        srt.append(f"{i}\n{srt_t(s['start'])} --> {srt_t(s['end'])}\n{s['text']}\n")
    (out / "prepis.srt").write_text("\n".join(srt))
    print("\n".join(lines))
    print(f"\nUloženo do {out}/ (prepis.txt, prepis.srt, prepis.json)", file=sys.stderr)


def cmd_render(a) -> None:
    need("ffmpeg")
    keep = []
    with open(a.keep, newline="") as f:
        for row in csv.reader(f):
            if not row or row[0].strip().lower() in ("start", "#") or row[0].startswith("#"):
                continue
            keep.append((parse_t(row[0]), parse_t(row[1])))
    if not keep:
        sys.exit("KEEP.csv je prázdný.")
    parts, labels = [], []
    for i, (s, e) in enumerate(keep):
        parts.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{i}];"
                     f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS[a{i}];")
        labels.append(f"[v{i}][a{i}]")
    fc = "".join(parts) + "".join(labels) + f"concat=n={len(keep)}:v=1:a=1[v][a]"
    total = sum(e - s for s, e in keep)
    print(f"… {len(keep)} úseků, výsledná délka {ts(total)}", file=sys.stderr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                    "-c:a", "aac", a.o], check=True)
    print(f"Hotovo: {a.o}", file=sys.stderr)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("prepis")
    pr.add_argument("video")
    pr.add_argument("--lang", default="cs")
    pr.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3")
    pr.add_argument("--pause", type=float, default=1.2, help="označit pauzy delší než N s")
    pr.add_argument("--out", help="výstupní složka (default vedle videa)")
    pr.set_defaults(func=cmd_prepis)
    r = sub.add_parser("render")
    r.add_argument("video")
    r.add_argument("keep")
    r.add_argument("-o", default="hruby-strih.mp4")
    r.set_defaults(func=cmd_render)
    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
