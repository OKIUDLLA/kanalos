---
name: yt-retention
description: Projde skript nebo přepis videa a najde místa, kde diváci odejdou – pomalý úvod, chybějící re-hooky, slabé přechody, natahování – a navrhne konkrétní opravy. Umí i číst graf udržení diváků z YouTube Studia. Použij pro "retence", "udržení diváků", "proč lidi odcházejí", "zkontroluj skript", "audience retention".
---

# yt-retention – kde ti diváci utíkají

## Vstupy
- Skript (`kanal/videa/{slug}/skript.md`) **nebo** přepis hotového videa,
- volitelně data z YouTube Studia: graf udržení (screenshot) nebo export, průměrná doba sledování, % v 30. sekundě.

## Postup A – před natáčením (skript)
Projdi skript po blocích ~30 s (≈ 70 slov) a každý ohodnoť:

| Blok | Čas | Energie 1–5 | Riziko odchodu | Proč | Oprava |
|---|---|---|---|---|---|

Hledej:
1. **Úvod delší než 30 s před první hodnotou** → zkrátit, hodnotu dopředu.
2. **Hook nepotvrzuje název/thumbnail** → největší propad v 0–10 s.
3. **Kontext a „proč“ před „co“** → divák chce výsledek, kontext až když ho to zajímá.
4. **> 90 s bez re-hooku, změny obrazu nebo otevřené smyčky.**
5. **Opakování** – stejná myšlenka dvakrát jinými slovy.
6. **Slabé přechody** („dál…“, „další věc je…“) → přechod jako otázka nebo kontrast.
7. **Prozrazení pointy příliš brzy** – smyčka se zavře a divák nemá proč zůstat.
8. **Signál konce** („tak to je vše“, „na závěr“) dřív než na úplném konci → lidi odejdou.

Výstup: tabulka + přepsané problémové pasáže (vedle sebe *původní → nové*) + odhad, kolik vteřin se ušetřilo.

## Postup B – po publikaci (data)
Čti graf udržení:
- **Prudký pád v 0–30 s** → nesoulad balení a hooku, nebo pomalý start.
- **Postupný sklon** je normální; **schod** = konkrétní moment → najdi ho v přepisu a pojmenuj příčinu.
- **Hrb nahoru** = lidé přetáčí zpět → nejzajímavější moment; z toho short a příští téma.
- **Benchmark (orientačně):** v 30. sekundě 60–70 % je dobré, průměrná doba sledování 40–50 % u 8–15 min videa je solidní. Porovnávej hlavně s vlastním mediánem kanálu.

Výstup: 3 nejdůležitější poučení → zapiš je do `kanal/KANAL.md`, sekce *Co funguje*, aby z nich čerpaly další skripty.
