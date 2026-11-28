---
name: yt-edit
description: Z hrubého záznamu udělá střihový list – co vystřihnout (vata, pauzy, přeřeky, opakované pokusy, natahování), kam dát B-roll, zoom, grafiku a titulky – a umí z něj rovnou vyrenderovat hrubý střih přes ffmpeg. Použij pro "co vystřihnout", "střih", "hrubý střih", "zkrátit video", "edit", "cut list", nebo když uživatel nahraje surový záznam.
---

# yt-edit – co z videa vystřihnout

## Vstupy
- Surový záznam (mp4/mov) **nebo** jeho přepis s časy,
- skript (`kanal/videa/{slug}/skript.md`), pokud existuje – porovnáš, co se odchýlilo,
- cílová délka.

## Postup

### 1. Přepis se slovními časy (Claude Code / terminál)
```bash
uv run --with faster-whisper python scripts/strih.py prepis natacka.mp4 --lang cs --out kanal/videa/{slug}/strih
```
Vznikne `prepis.txt` (věty s časy, ⏸ pauzy > 1,2 s, ⚠ vata), `prepis.srt` (titulky) a `prepis.json`.
Bez terminálu: požádej uživatele o přepis/titulky s časy (např. export z CapCutu, Descriptu, YouTube).

### 2. Střihový list
Projdi přepis a označ:
| Kategorie | Co hledat | Akce |
|---|---|---|
| **Opakované pokusy** | Stejná věta 2–3×; nech **poslední** povedenou | střih |
| **Vata a přeřeky** | ehm, hm, nedokončené věty, „počkej, znova“ | střih |
| **Mrtvé pauzy** | > 1,2 s bez akce na obraze | zkrátit na 0,3 s |
| **Natahování** | Stejná myšlenka podruhé jinými slovy, zbytečný kontext | střih |
| **Pomalý start** | Vše před první hodnotou (pozdravy, „tak jo, takže…“) | střih |
| **Mimo skript** | Odbočky, které nepomáhají slibu videa | střih nebo zkrátit |
| **Silné momenty** | Vtip, emoce, výsledek, překvapení | ponechat + zvýraznit (zoom, SFX) → kandidát na short |

Výstup jako tabulka: `od – do | akce | důvod`. Pak **seznam úseků k ponechání** uložený jako `kanal/videa/{slug}/strih/keep.csv`:
```
start,end,poznamka
0:04.2,0:31.0,hook
0:33.5,1:58.0,kapitola 1
```

### 3. Vizuální vrstva
Ke každému ponechanému úseku navrhni (max. 1 změna za 5–10 s u talking-head):
- **B-roll / screen** – co přesně ukázat,
- **zoom** (punch-in 110–120 %) na pointách,
- **text na obrazovce** – klíčová čísla, názvy nástrojů,
- **SFX / hudba** – jen u přechodů a pointy, ne pod mluveným slovem nahlas.

### 4. Hrubý střih (volitelně)
```bash
python3 scripts/strih.py render natacka.mp4 kanal/videa/{slug}/strih/keep.csv -o kanal/videa/{slug}/strih/hruby-strih.mp4
```
Hrubý střih je podklad pro finální úpravu v CapCutu / DaVinci / Premiere, ne finální video.

### 5. Shrnutí
Původní délka → nová délka, kolik % vystřiženo, 3 nejsilnější momenty (→ `/yt-shorts`), a jestli hook do 30 s pořád funguje (→ `/yt-retention`).

## Pravidla
- Nikdy nestříhej uprostřed slova – drž se slovních časů z `prepis.json`, přidej 0,1 s rezervu.
- Pokud se po střihu ztratí smysl věty, raději nech celou větu.
- Jump cuty jsou u talking-head v pořádku; zakryj je zoomem nebo B-rollem, když jich je hodně za sebou.
