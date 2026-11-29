---
name: yt-viral
description: Virality skill – najde na YouTube videa, která se ve tvém tématu chytla (outliery = výrazně víc zhlédnutí než medián jejich kanálu), rozebere jejich názvy, hooky a strukturu a vymyslí z toho nápady na videa tvým stylem pro tvoje publikum. Pracuje s reálnými daty přes yt-dlp (bez API klíče). Použij, když uživatel chce nápady na videa, "co funguje v mé nice", průzkum konkurence, virální témata, outliery.
---

# yt-viral – co se ve tvém tématu chytlo a proč

Princip: **neodhaduj, co bude fungovat – najdi, co už fungovalo nad rámec velikosti kanálu.**
Video s 50k zhlédnutí na kanálu, kde má medián 2k, je silnější signál než 500k u kanálu s mediánem 400k.

## Postup

### 1. Kontext
Přečti `kanal/KANAL.md` (téma kanálu, publikum, pilíře, styl). Pokud chybí, zeptej se na téma a publikum dvěma otázkami, nebo navrhni `/yt-start`.

### 2. Dotazy
Vymysli 3–5 vyhledávacích dotazů tak, jak je píše **divák**, ne tvůrce (např. „jak začít investovat“, ne „investiční vzdělávání“). Kombinuj:
- hlavní téma kanálu (česky),
- 1–2 podtémata z pilířů,
- 1 anglickou variantu – **jazyková arbitráž**: téma, které se chytlo v angličtině a v češtině ho ještě nikdo pořádně neudělal, je jedna z nejlepších příležitostí.

### 3. Data (Claude Code / Cowork s terminálem)
```bash
python3 scripts/yt_data.py outliers "dotaz 1" "dotaz 2" "dotaz 3" --period year --limit 30 --out kanal/research
```
Volby: `--period week|month|year|any`, `--shorts` (jen shorts), `--min-outlier 3` (přísnější), `--min-duration 240` (odfiltruje shorts u long-formu).
Pokud chybí `yt-dlp`: `brew install yt-dlp` nebo `uv tool install yt-dlp`.
**Bez terminálu (claude.ai):** použij web search („site:youtube.com …“), u kandidátů porovnej zhlédnutí s typickým videem kanálu a uveď, že čísla jsou orientační.

Pozor: YouTube někdy zobrazí zahraniční názvy automaticky přeložené do češtiny – u podezřele „českých“ názvů velkých zahraničních kanálů ověř originál.

### 4. Rozbor top 5–8 outlierů
U nejlepších stáhni prvních ~60 s přepisu:
```bash
python3 scripts/yt_data.py transcript URL --seconds 60
```
Pro každé video vyplň:

| Prvek | Co zjišťuješ |
|---|---|
| **Téma** | Jaký problém/touhu řeší? Proč teď? |
| **Název** | Vzorec (viz `../yt-package/references/nazvy.md`), emoce, konkrétnost, číslo, slovo „ty“ |
| **Thumbnail** | Odhadni z názvu a kanálu; pokud máš obrázek, popiš: tvář/emoce, 1 objekt, text ≤ 4 slova, kontrast |
| **Hook (0–30 s)** | Který vzorec z `../yt-script/references/hooky.md`, co slibuje, jak rychle se dostane k věci |
| **Struktura** | Seznam / příběh / experiment / srovnání / návod; kde jsou re-hooky |
| **Proč to přestřelilo kanál** | 1 věta – tohle je ten přenositelný princip |

### 5. Vzorce → nápady tvým stylem
Z rozborů vytáhni 3–5 **přenositelných vzorců** (ne témat!). Např. „srovnání 3 placených nástrojů za stejnou cenu + verdikt pro konkrétní typ člověka“.
Pak vygeneruj **10 nápadů** pro uživatelův kanál. Každý nápad:
- pracovní název (2 varianty),
- koncept thumbnailu jednou větou,
- hook – první věta, jak by ji řekl uživatel (podle sekce *Hlas a styl*),
- na kterém outlieru stojí (odkaz) a jaký vzorec přebírá,
- skóre 1–5: **poptávka** (síla outlierů) × **fit** (pilíře, odlišení) × **náročnost** (čas/zdroje – obráceně).

### 6. Výstup
Ulož `kanal/research/viral-{téma}-{datum}.md`: tabulka outlierů, rozbory, vzorce, 10 nápadů seřazených podle skóre. Doporuč top 3 a nabídni rovnou `/yt-script` pro vítěze.

## Pravidla
- Nikdy nekopíruj cizí video 1:1. Přebírej **vzorec**, téma podej přes uživatelovu zkušenost a odlišení.
- Outlier u malého kanálu (< 1k odběratelů) ber s rezervou – stačí jeden sdílený odkaz. Hledej vzorce, které se opakují u více kanálů.
- Pokud data nic nenajdou, rozšiř období (`--period any`), změň dotazy, nebo sniž `--min-outlier`.
