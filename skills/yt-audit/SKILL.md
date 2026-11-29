---
name: yt-audit
description: Audit YouTube kanálu na reálných datech – co funguje a co ne, trend posledních videí, porovnání s konkurencí, balení, frekvence, pilíře – a 5 konkrétních priorit, co změnit. Použij pro "audit kanálu", "proč mi kanál neroste", "zhodnoť můj kanál", "analýza konkurence", "channel review".
---

# yt-audit – diagnóza kanálu

## Vstupy
Handle nebo URL kanálu, 2–4 konkurenční kanály (z `kanal/KANAL.md` nebo se zeptej), volitelně data z YouTube Studia (`/yt-analytics`).

## Postup

### 1. Data
```bash
python3 ../yt-viral/scripts/yt_data.py channel @mujkanal --videos 50 --with-shorts
python3 ../yt-viral/scripts/yt_data.py channel @konkurent1 --videos 30
```
Bez terminálu: požádej o seznam posledních 20 videí se zhlédnutími (YouTube Studio → Obsah → export) nebo použij web search.

### 2. Diagnóza – projdi těchto 8 oblastí
| Oblast | Co zjišťuješ | Signál problému |
|---|---|---|
| **Trend** | medián posledních 10 vs. starších videí | pokles > 30 % |
| **Rozptyl** | top 5 vs. bottom 5 – co mají společného | top videa jsou z jiného tématu než většina obsahu |
| **Téma** | drží se videa pilířů? | 4+ různých témat bez souvislosti |
| **Balení** | názvy a thumbnaily top vs. bottom | bottom = vágní názvy, žádná konkrétnost |
| **Hook** | přepis prvních 30 s 2 top a 2 bottom videí (`transcript --seconds 30`) | pomalý start, intro, pozdravy |
| **Frekvence** | pravidelnost vydávání | dlouhé pauzy, nárazovost |
| **Shorts vs long** | medián shorts vs. long; přivádí shorts diváky? | shorts z jiného tématu než long |
| **Konkurence** | jejich medián, outliery, formáty, co oni nedělají | stejné formáty, nic odlišného |

### 3. Výstup
`kanal/audit-{datum}.md`:
1. **Shrnutí ve 3 větách** – v jakém stavu kanál je.
2. **Čísla** – tabulka (medián, trend, top/bottom, shorts).
3. **Co funguje** – 3 věci, které dělat víc (s odkazy na videa).
4. **Co nefunguje** – 3 věci, které přestat dělat.
5. **5 priorit na 30 dní**, seřazené podle dopadu/námahy, každá s měřitelným cílem.
6. **3 nápady na videa**, které staví na nejlepších vlastních outlierech.

Doplň poučení do `kanal/KANAL.md` → *Co funguje*.

## Pravidla
- Malý kanál (< 20 videí): méně statistiky, víc kvalitativního rozboru balení a hooků.
- Čísla ze záložky Videa jsou zaokrouhlená – stačí na trendy, ne na přesné výpočty.
- Buď upřímný, ale konkrétní: místo „zlepši thumbnaily“ napiš, co přesně na kterém thumbnailu změnit.
