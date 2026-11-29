---
name: yt-package
description: Navrhne "balení" videa – názvy a koncepty thumbnailů, které k sobě sedí (každý řekne něco jiného), plus zadání pro grafika nebo prompt pro generátor obrázků a plán A/B testu. Použij, když uživatel chce "název videa", "thumbnail", "náhledovka", "CTR", "proč nikdo neklikne", nebo má skript a potřebuje balení.
---

# yt-package – název + thumbnail jako jeden celek

Divák se rozhoduje za ~1 s. Název a thumbnail **neopakují totéž** – thumbnail ukáže emoci/výsledek, název dodá kontext a zvědavost.

## Vstupy
`kanal/KANAL.md` (publikum, styl), téma a slib videa (ideálně `kanal/videa/{slug}/skript.md`), případně outliery z `kanal/research/`.

## Postup

1. **Slib videa jednou větou** (z hooku). Balení musí slibovat přesně to, co hook v prvních 5 s potvrdí.
2. **15 názvů** podle vzorců z `references/nazvy.md` – aspoň 5 různých vzorců. Pravidla:
   - ideálně ≤ 55 znaků (nesmí se uříznout na mobilu), klíčové slovo na začátku, pokud jde o vyhledávané téma,
   - konkrétnost: čísla, čas, peníze, jména nástrojů,
   - žádný clickbait, který video nesplní,
   - česky přirozeně – přečti nahlas; když to zní jako překlad, přepiš.
3. **Vyber top 3** a ke každému navrhni **thumbnail koncept** podle `references/thumbnaily.md`:
   - hlavní prvek (tvář + emoce / objekt / před-po),
   - text na thumbnailu ≤ 4 slova, **jiný** než název,
   - barvy a kontrast vůči YouTube (bílé/tmavé UI) a vůči konkurenci ve tvém tématu,
   - kompozice (kde je tvář, kde text, co je vpravo dole – tam je délka videa).
4. **Test „1 sekundy“**: popiš, co divák pochopí, když thumbnail uvidí 1 s ve velikosti palce. Pokud nic – zjednoduš.
5. **Výstup pro výrobu:**
   - zadání pro grafika (rozměr 1280×720, prvky, fonty, barvy, reference),
   - nebo prompt pro generátor obrázků (scéna, osvětlení, styl, prázdné místo na text; tvář uživatele vlož až ve střihu – nevymýšlej ji),
   - **A/B test**: YouTube „Test & Compare“ umí až 3 thumbnaily – navrhni 3 varianty, které se liší jednou proměnnou (emoce / text / barva).

Ulož `kanal/videa/{slug}/baleni.md`.

## Kontrola
- [ ] Název a thumbnail dohromady vyvolají otázku, na kterou odpoví video
- [ ] Text na thumbnailu neopakuje název
- [ ] Čitelné na mobilu (max 4 slova, velké písmo)
- [ ] Hook skriptu potvrdí slib do 5 s
