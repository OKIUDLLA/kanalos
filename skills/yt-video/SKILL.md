---
name: yt-video
description: Celý workflow jednoho videa od nápadu po upload – postupně spustí výzkum, skript, balení, kontrolu retence, střih, shorts, publikaci a repurpose, a vede složku videa se stavem. Použij, když uživatel chce "udělej celé video", "od nápadu po upload", "nové video", "pipeline", nebo neví, kde začít.
---

# yt-video – od nápadu po upload

Orchestrátor. Sám nic nepíše od nuly – volá ostatní `yt-*` skilly ve správném pořadí a hlídá stav.

## Start
1. Ověř `kanal/KANAL.md`. Chybí → nejdřív `/yt-start`.
2. Zjisti, kde uživatel je: má téma? skript? natočeno? sestříháno?
3. Vytvoř/aktualizuj `kanal/videa/{slug}/STAV.md`:

```markdown
# {pracovní název}
- [ ] 1. Nápad ověřen daty            → /yt-viral
- [ ] 2. Balení (název + thumbnail)   → /yt-package   ← před skriptem!
- [ ] 3. Skript                       → /yt-script
- [ ] 4. Kontrola retence             → /yt-retention
- [ ] 5. Natočeno                     (uživatel)
- [ ] 6. Střihový list / hrubý střih  → /yt-edit
- [ ] 7. Shorts                       → /yt-shorts
- [ ] 8. Publikační balíček           → /yt-publish
- [ ] 9. Repurpose                    → /yt-repurpose
- [ ] 10. Po 48 h: komentáře + data   → /yt-comment, /yt-analytics
```

## Pořadí a proč
- **Balení před skriptem.** Když nejde vymyslet název a thumbnail, na který bys sám klikl, video nenatáčej – změň úhel. Skript pak plní slib balení.
- **Retence před natáčením.** Oprava ve skriptu stojí minuty, ve střihu hodiny.
- **Shorts z hotového střihu**, ne z nápadu – nejsilnější momenty poznáš až z nahrávky.

## Průběh
Po každém kroku: ukaž výstup stručně, zaškrtni v `STAV.md`, zeptej se na pokračování (nebo pokračuj, pokud uživatel řekl „udělej to celé“). U kroků, které dělá uživatel (natáčení), připrav **natáčecí podklad**: skript na čtecí zařízení, seznam záběrů (A-roll, B-roll, screeny), checklist techniky (zvuk, světlo, pozadí, nabitá baterie, volné místo).

## Konec
Shrnutí: co je hotové, co zbývá, kdy video vyjde, a 1 věc, kterou se z tohoto videa naučit (zapsat do `kanal/KANAL.md`).
