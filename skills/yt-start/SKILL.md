---
name: yt-start
description: Založí "bibli kanálu" (kanal/KANAL.md) – niku, publikum, styl, pilíře obsahu, konkurenci a cíle – ze které čtou všechny ostatní yt-* skilly, aby výstupy byly tvým stylem. Použij jako první krok, když uživatel zakládá YouTube kanál, chce "nastavit kanál", "onboarding", "kdo je moje publikum", nebo když jiný yt-* skill nenajde kanal/KANAL.md.
---

# yt-start – bible kanálu

Všechny ostatní skilly (`yt-script`, `yt-package`, `yt-viral`, …) čtou soubor `kanal/KANAL.md`.
Bez něj píšou genericky. S ním píšou **tvým hlasem, pro tvoje publikum**. Tenhle skill ho vytvoří.

## Postup

1. **Zjisti, jestli `kanal/KANAL.md` už existuje.** Pokud ano, nabídni aktualizaci konkrétních sekcí místo přepsání.
2. **Rozhovor – max. 8 otázek, po jedné nebo po dvou.** Neptej se na nic, co si můžeš zjistit sám.
   1. O čem kanál je, jednou větou? Pro koho? (Ne „pro všechny“.)
   2. Co má divák po zhlédnutí umět / vědět / cítit?
   3. Odkaz na tvůj kanál (pokud existuje) a 3–5 kanálů, které sleduješ nebo jim konkuruješ.
   4. Formát: long-form, shorts, obojí? Tvář na kameře, voiceover, screencast?
   5. Kolik času týdně reálně máš? (Určuje plán – raději 1 video týdně dlouhodobě než 3 a vyhořet.)
   6. Jak mluvíš? Tykání/vykání, humor, slang, spisovně? Pošli 1–2 odstavce svého textu nebo přepis videa.
   7. Čím se odlišuješ? (Zkušenost, příběh, přístup, výsledky.)
   8. Cíl na 90 dní a na 12 měsíců (odběratelé, příjmy, leady pro byznys…) a jak kanál vydělává.
3. **Pokud existuje kanál a je k dispozici `yt-dlp`**, stáhni data místo ptaní:
   `python3 ../yt-viral/scripts/yt_data.py channel @handle --videos 40`
   a z top/bottom videí odvoď, co publikum chce (zapiš do sekce *Co funguje*).
4. **Pokud uživatel dodal ukázku textu/přepisu**, vytáhni z ní hlas: délku vět, typická slova, oslovení, humor, co nikdy neříká.
5. Vyplň šablonu `templates/KANAL.md` a ulož do `kanal/KANAL.md` (vytvoř složku `kanal/`, do ní budou chodit i výstupy ostatních skillů: `kanal/videa/`, `kanal/research/`, `kanal/plan/`).
6. Na konci shrň ve 3 bodech, co je na kanálu nejsilnější, a navrhni další krok – typicky `/yt-viral` pro první nápady.

## Pravidla

- Publikum popisuj konkrétně: věk, situace, problém, co už zkusili, jakými slovy to sami říkají.
- Pilíře obsahu: 3–4, ne víc. Každý pilíř = typ videa, který lze opakovat (série), ne jednorázové téma.
- Když uživatel odpoví vágně, navrhni 2–3 konkrétní varianty a nech ho vybrat.
- V claude.ai (bez souborů) vypiš hotový KANAL.md a doporuč vložit ho do *Project knowledge*.
