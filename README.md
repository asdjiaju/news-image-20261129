# The Daily World — Sunday 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/asdjiaju/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/asdjiaju/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-image summary of Sunday 29 November 2026's world news, built for
the make.fun bounty **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100 USDC, top 50 entries paid).

## What is in the picture

A newspaper front page, **THE DAILY WORLD**, dated **SUNDAY,
29 NOVEMBER 2026**, with sixteen stories from six regions:

- **Lead, Spain** — Spaniards vote in a snap general election; the
  conservative People's Party leads most polls but may need the
  far-right Vox to govern after eight years of Socialist rule.
- **Strait of Hormuz** — Iran says two tankers hit naval mines; the
  U.S. says it disabled a ship breaching its blockade; the rial passes
  3 million to the dollar. (Reported — Iran's claim.)
- **Kyiv, Ukraine** — Russia says it downed 1,246 Ukrainian drones
  overnight, among the war's highest counts; strikes kill at least 10.
- **Taipei, Taiwan** — the ruling DPP doubles its local seats to 10 of
  22, taking Taichung; the KMT holds Taipei with Chiang Wan-an re-elected.
- **Pakistan / Saudi Arabia** — Pakistan sends troops to Saudi Arabia
  as the coalition intercepts Houthi missiles aimed at Riyadh.
- **The Hague** — former Philippine president Rodrigo Duterte goes on
  trial at the ICC over his war on drugs.
- **The day in UTC** — a M6.7 quake in Kamchatka (01:15 local, no
  tsunami threat); Netanyahu offers Eisenkot the premiership first;
  the largest U.S. bank failure since 2024; a pro-EU rally in Tbilisi.
- **Also today** — Myanmar airstrikes kill 60+, including at a wedding;
  a blast near a school in Afghanistan kills 10 pupils; the UN condemns
  a Gaza strike that killed two MSF staff; Uganda starts Africa's first
  mRNA Ebola vaccine trial; the Coalition wins Victoria, Australia;
  Britain's welfare department goes offline after a cyberattack.

Every story names its sources on the page and carries a
confirmed/reported tag; the full source links are in `sources.txt`.
The six illustrations are AI-generated in this session for this entry
— no photographs, no text baked into the artwork.

## Files

- `main.py` — the entry point: writes `entry.png` to `/output/entry.png`
  (Python 3.13, standard library only, no network). Two runs write
  identical bytes.
- `entry.png` — the front page, 1024×1024, under 1 MiB.
- `compose_front_page.py` — the Pillow script that laid out the page
  from the six-panel illustration poster made in this session.
- `sources.txt` — the reporting behind every story.
- `LICENSE` — MIT.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or any directory
```

## Build notes

The poster was generated as one 2×3 grid (1280×1920) with no text,
no faces and no logos: a Spanish ballot box and booth, a tanker in a
strait at dusk, drones over a night city, a Taipei ballot box with
lanterns, a transport plane over desert dunes, and a courthouse with
scales of justice. The compose script crops each panel to its slot,
then draws the masthead, headlines, bodies, source lines and the UTC
timeline with Pillow and DejaVu fonts. The layout is deterministic:
no randomness, no clock reads, no network, so the output is stable
run after run.
