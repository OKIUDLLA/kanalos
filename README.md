# KanálOS – YouTube kanál s Claude, česky

15 skillů, které z Claude udělají tvůj YouTube tým: výzkumníka, scenáristu, grafika, střihače, SEO specialistu, community managera i obchodníka. Všechny čtou jednu **bibli kanálu** (`kanal/KANAL.md`), takže píšou tvým hlasem pro tvoje publikum.

| Skill | Co dělá |
|---|---|
| `/yt-start` | Založí bibli kanálu – téma, publikum, hlas, pilíře, cíle |
| `/yt-viral` | Najde videa, která se ve tvém tématu chytla (**reálná data**, outlier skóre), rozebere je a vymyslí nápady tvým stylem |
| `/yt-script` | Skript s hookem podle 25 vzorců, re-hooky, CTA |
| `/yt-package` | Názvy + thumbnaily, které k sobě sedí, zadání pro grafika, A/B test |
| `/yt-retention` | Najde místa, kde diváci odejdou, a opraví je |
| `/yt-edit` | Přepis s časy → co vystřihnout → **hrubý střih přes ffmpeg** |
| `/yt-shorts` | Nejsilnější momenty pro Shorts/Reels/TikTok s časy |
| `/yt-publish` | Popis, kapitoly, tagy, připnutý komentář, checklist |
| `/yt-comment` | Odpovědi tvým hlasem + nápady z komentářů |
| `/yt-plan` | Týdenní plán podle reálného času |
| `/yt-audit` | Audit kanálu a konkurence na datech |
| `/yt-analytics` | Export z YouTube Studia → rozhodnutí (co přebalit, co točit víc) |
| `/yt-repurpose` | 1 video → LinkedIn, karusel, newsletter, článek |
| `/yt-sponsor` | Media kit, ceník, oslovení značek, integrace sponzora |
| `/yt-video` | Celý workflow od nápadu po upload |

## Instalace

### Claude Code (doporučeno – funguje vše včetně dat a střihu)
```bash
claude plugin marketplace add OKIUDLLA/kanalos
claude plugin install kanalos@kanalos
```
V aplikaci Claude Desktop (Cowork): Customize → Plugins → Add marketplace → `OKIUDLLA/kanalos`.

Pro datové funkce (macOS):
```bash
brew install yt-dlp ffmpeg uv
```
Windows: `winget install yt-dlp.yt-dlp Gyan.FFmpeg astral-sh.uv`

### claude.ai (web / aplikace)
1. Nastavení → Možnosti → zapni **Spouštění kódu a vytváření souborů**.
2. Stáhni ZIPy z [posledního vydání](https://github.com/OKIUDLLA/kanalos/releases/latest).
3. Customize → Skills → **+ → Upload a skill** → nahraj ZIP každého skillu, který chceš (začni `yt-start`, `yt-viral`, `yt-script`, `yt-package`).
4. Bibli kanálu vlož do **Project knowledge** projektu „Můj kanál“.

V claude.ai nefunguje stahování dat z YouTube a střih přes ffmpeg – `yt-viral` a `yt-audit` pak použijí web search a orientační čísla.

## Jak začít
1. `/yt-start` – 10 minut rozhovoru, vznikne `kanal/KANAL.md`
2. `/yt-viral` – 10 nápadů podložených daty
3. `/yt-video` – provede tě prvním videem od nápadu po upload

## Struktura výstupů
```
kanal/
  KANAL.md            bible kanálu
  research/           outliery, nápady
  videa/{slug}/       STAV.md, skript, balení, střih, shorts, publikace
  plan/               týdenní plány
```

Licence: MIT.
