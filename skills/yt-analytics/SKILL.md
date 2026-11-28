---
name: yt-analytics
description: Přečte export nebo screenshoty z YouTube Studia (CSV/XLSX – zhlédnutí, CTR zobrazení, průměrná doba sledování, udržení, zdroje návštěvnosti, odběratelé) a přeloží je do rozhodnutí – co točit víc, co opravit, které video přebalit. Použij pro "analytika", "YouTube Studio", "statistiky", "CTR", "proč video nejde", "export dat", "data z kanálu".
---

# yt-analytics – z čísel rozhodnutí

## Vstupy
- YouTube Studio → **Analytika → Rozšířený režim → Export (CSV)**, ideálně tabulka *Obsah* za 90 dní se sloupci: zhlédnutí, doba sledování, průměrná doba sledování, % zhlédnutí, zobrazení, CTR zobrazení, odběratelé,
- nebo screenshoty grafů (udržení, zdroje návštěvnosti),
- `kanal/KANAL.md` (cíle).

## Postup

### 1. Načti a vyčisti
V Claude Code načti CSV (pandas nebo csv modul), odstraň řádek „Celkem“, sjednoť desetinné čárky. Shrň: počet videí, období, celkové hodnoty.

### 2. Matice balení × obsah
Pro každé video porovnej s mediánem kanálu:
| | **Vysoké udržení** | **Nízké udržení** |
|---|---|---|
| **Vysoké CTR** | ⭐ Hit – udělat pokračování / sérii | Slib nesplněn → oprav hook, zkrať úvod |
| **Nízké CTR** | 💎 Skrytý poklad → **přebal** (nový název + thumbnail) | Téma nezajímá → nedělat |

Přebalení starého videa se skrytým pokladem je nejlevnější růst – vypiš konkrétní videa.

### 3. Zdroje návštěvnosti
- **Procházení/Doporučená** vysoko → algoritmus video tlačí, rozhoduje balení a udržení,
- **Vyhledávání** vysoko → evergreen téma, investuj do SEO (`/yt-publish`) a aktualizací,
- **Externí** → odkud (web, sociální sítě) – posílit,
- **Shorts feed** → přivádí shorts odběratele i na long-form? (porovnej odběratele z shorts).

### 4. Benchmarky (orientační, vždy porovnávej hlavně s vlastním mediánem)
- CTR zobrazení: 2–10 % běžně; nové video ho má zpočátku vyšší,
- průměrné % zhlédnutí: u 8–15 min videa 35–50 % je dobré,
- odběratelé na 1 000 zhlédnutí: srovnej mezi videi – ukazuje, které téma buduje publikum.

### 5. Výstup
`kanal/analytika-{datum}.md`:
1. 3 hlavní zjištění (čísly),
2. matice s videi,
3. **akční seznam**: přebalit (které), pokračování (které), přestat (co), opravit hooky (které),
4. 1 experiment na další 2 týdny s hypotézou a metrikou.

Poučení zapiš do `kanal/KANAL.md` → *Co funguje*.
