---
name: yt-publish
description: Připraví kompletní publikační balíček – popis s klíčovými slovy, kapitoly s časy, tagy, připnutý komentář, koncové obrazovky, playlist a checklist před zveřejněním. Použij pro "popis videa", "kapitoly", "chapters", "SEO", "tagy", "publikace", "upload", "co napsat pod video".
---

# yt-publish – vše, co patří k uploadu

## Vstupy
Přepis nebo finální skript s časy, název (z `/yt-package`), `kanal/KANAL.md` (CTA, odkazy, playlisty).

## Postup

### 1. Klíčová slova
Urči 1 hlavní a 3–5 vedlejších frází **tak, jak je lidé píšou** (1. pád, hovorově). Ověř našeptávačem YouTube (napiš začátek fráze do vyhledávání) nebo `../yt-viral/scripts/yt_data.py outliers "fráze" --period year` – kolik videí a jak silných na frázi existuje.

### 2. Popis
```
{1–2 věty: co divák získá + hlavní klíčové slovo přirozeně v první větě}
{hlavní CTA z bible kanálu + odkaz}

⏱ Kapitoly
0:00 {hook – pojmenuj jako slib, ne „Úvod“}
…

🔗 Odkazy zmíněné ve videu
…

{2–3 věty o kanálu + vedlejší klíčová slova}
```
Prvních ~150 znaků je vidět pod videem a ve vyhledávání – musí prodávat.

### 3. Kapitoly
- První musí být `0:00`, min. 3 kapitoly, každá ≥ 10 s.
- Názvy kapitol = mini-názvy (zvědavost + klíčové slovo), ne „Část 2“.
- Bere se z přepisu: najdi změny tématu, dej čas začátku věty.

### 4. Tagy
5–10 tagů: hlavní fráze, varianty, překlepy, název kanálu. (Mají malou váhu – nezdržovat.)

### 5. Připnutý komentář
Otázka, která vyvolá diskusi (ne „dejte like“), nebo doplňující zdroj/odkaz. Napiš 3 varianty.

### 6. Koncová obrazovka a playlist
- Konec videa (posledních 5–20 s): doporuč **konkrétní další video** z kanálu a proč na něj navazuje.
- Playlist: do kterého pilíře/série video patří.

### 7. Checklist před zveřejněním
- [ ] Název ≤ 55 znaků, thumbnail 1280×720 (+ 2 varianty do Test & Compare)
- [ ] Popis, kapitoly, odkazy funkční
- [ ] Titulky nahrány (`prepis.srt` z `/yt-edit`) – zlepšuje přístupnost i vyhledávání
- [ ] Koncová obrazovka + karta v místě, kde to dává smysl
- [ ] Jazyk videa a titulků nastaven na češtinu
- [ ] Short/teaser připravený na den vydání (`/yt-shorts`)
- [ ] Čas vydání podle toho, kdy je publikum online (YouTube Studio → Publikum)
- [ ] První hodina: odpovídat na komentáře (`/yt-comment`)

Ulož `kanal/videa/{slug}/publikace.md`.
