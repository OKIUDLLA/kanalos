---
name: yt-script
description: Napíše skript YouTube videa (long-form i short) tvým hlasem – vybere a napíše hook podle 25 vzorců, postaví strukturu s re-hooky proti odchodu diváků a CTA. Použij, když uživatel chce "napiš skript", "scénář", "hook", "úvod videa", "co mám říct ve videu", nebo má téma a chce z něj natáčecí podklad.
---

# yt-script – skript, který udrží diváka

## Vstupy
1. Přečti `kanal/KANAL.md` – hlavně *Hlas a styl*, *Publikum*, *Hlavní CTA*. Bez něj se zeptej na tykání/vykání a publikum.
2. Téma / pracovní název. Pokud existuje `kanal/research/viral-*.md`, použij vzorec, ze kterého nápad vznikl.
3. Formát: long-form (cílová délka) nebo short (≤ 60 s). Na kameře / voiceover / screencast.
4. Co uživatel k tématu ví, zažil, čísla, příběhy – **zeptej se, pokud chybí**. Skript bez vlastní zkušenosti je generický.

## Postup

### 1. Slib videa (jedna věta)
„Po tomhle videu divák {výsledek}, i když {překážka}.“ Pokud to nejde napsat, téma je moc široké – zúž ho.

### 2. Hook – 3 varianty
Vyber 3 různé vzorce z `references/hooky.md`, které sedí k tématu a názvu. Hook musí:
- **potvrdit klik** – první věta navazuje na název a thumbnail (divák musí vědět, že je na správném místě),
- do 5 s říct, co divák dostane, a do 15 s proč tomu věřit (důkaz/sázka),
- do 30 s otevřít smyčku, která se zavře až později.
Ke každé variantě: odhadovaná **síla hooku 1–10** a proč. Doporuč jednu.

### 3. Struktura
Vyber z `references/struktury.md` podle typu videa. Pro long-form:
- každých 60–90 s **re-hook** (malé otevření smyčky, změna tempa, „ale tady to začne být zajímavé“),
- nejsilnější bod **ne na konec** – dej ho jako druhý (kolem 30–40 %), kde se ztrácí nejvíc lidí,
- žádné dlouhé intro, žádné „ahoj, vítejte u dalšího videa“, žádná prosba o odběr v prvních 60 s.

### 4. Skript
Piš **mluveným jazykem** podle *Hlasu*: krátké věty, ty/vy dle bible, žádné knižní obraty. Formát:

```
[0:00] HOOK
(obraz: co je vidět – B-roll, screen, text na obrazovce)
Text, který se říká.

[0:30] KAPITOLA 1 – {název kapitoly}
…
>> RE-HOOK: …
```
Pro short: 1 myšlenka, hook v první větě (≤ 2 s), payoff do 45 s, smyčka – poslední věta navazuje na první.

### 5. CTA
Jedno hlavní CTA z bible kanálu, ve chvíli, kdy divák dostal hodnotu (ne na začátku). Konec: přechod na další video („pokud tě zajímá X, tady…“), ne „tak to je ode mě vše“.

### 6. Kontrola před odevzdáním
- [ ] První věta navazuje na název a thumbnail
- [ ] Slib zazní do 15 s
- [ ] Re-hook aspoň každých 90 s
- [ ] Žádná věta, kterou by uživatel nikdy neřekl
- [ ] Každá kapitola má konkrétní příklad/číslo/příběh
- [ ] Délka odpovídá: ~140 slov = 1 minuta mluveného slova

Ulož `kanal/videa/{slug}/skript.md`. Nabídni `/yt-retention` (kontrola) a `/yt-package` (název + thumbnail), pokud ještě nejsou.
