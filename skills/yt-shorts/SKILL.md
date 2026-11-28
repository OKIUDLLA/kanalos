---
name: yt-shorts
description: Najde v dlouhém videu nejsilnější momenty pro Shorts/Reels/TikTok (s časy od–do) a napíše k nim hook, text na obrazovce a popisek; umí i napsat samostatné shorts skripty z nápadu. Použij pro "shorts", "reels", "tiktok", "krátká videa", "vystřihni klipy", "z dlouhého videa udělej krátká".
---

# yt-shorts – krátká videa, která přivedou diváky na long-form

## Režim A – klipy z dlouhého videa
Vstup: přepis s časy (`kanal/videa/{slug}/strih/prepis.txt` z `/yt-edit`, nebo titulky).

1. Najdi **8–12 kandidátů** (15–60 s), které fungují **bez kontextu**:
   - jedna ucelená myšlenka s pointou,
   - silná první věta (nebo se dá začít uprostřed, kde silná je),
   - emoce, číslo, kontroverze, „aha“ moment, vtip, výsledek.
2. Ohodnoť každý 1–10: **hook** (první 2 s), **samostatnost**, **payoff**, **sdílitelnost**. Vyber top 5.
3. Pro každý napiš:
   - `od – do` (zaokrouhli na hranici věty, case začni až 0,2 s před slovem),
   - **nová první věta**, pokud originál začíná pomalu (namluvit / text na obrazovce),
   - **text na obrazovce** v prvních 2 s (≤ 6 slov),
   - **titulky**: velké, 2–4 slova na řádek, klíčové slovo zvýraznit,
   - **smyčka**: jak navázat konec na začátek,
   - popisek + 3–5 hashtagů, **odkaz na plné video** (Shorts: „související video“).
4. Výstup jako tabulka + `kanal/videa/{slug}/shorts.md`. Pro vystřižení použij `../yt-edit/scripts/strih.py render` s jedním řádkem v keep.csv a pak reframe na 9:16 v editoru (nebo `ffmpeg -vf "crop=ih*9/16:ih"` pro centrovaný záběr).

## Režim B – shorts od nuly
Z tématu nebo outlieru (`/yt-viral --shorts`) napiš 5 skriptů podle struktury *Short* z `../yt-script/references/struktury.md`:
- věta 1 = hook i téma (≤ 2 s),
- 1 myšlenka, 3 beaty, payoff do 45 s,
- 100–140 slov max,
- poslední věta navazuje na první.

## Pravidla
- Shorts publikum ≠ long-form publikum. Hodnoť short podle toho, kolik přivede odběratelů a kliků na long-form, ne jen podle zhlédnutí.
- Nepoužívej hudbu s autorskými právy mimo knihovnu platformy.
- Na IG/TikTok stejný klip, ale vlastní popisek a CTA pro danou platformu.
