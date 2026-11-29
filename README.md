# Sunday 29 November 2026: the world in one day — 33 dated stories, 5 regions, 13 drawn, claims labelled

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/firlifirrizqi/news-image-29nov-makefun/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/firlifirrizqi/news-image-29nov-makefun/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One newspaper front page that sums up **Sunday 29 November 2026** in
**33 stories** from **5 regions** (Europe 6, Asia 8, Middle East 7,
Americas 6, Africa 6), drawn entirely in code as a single 1024×1024
PNG. Entry for make.fun's "Sum up 29 November's world news in one
image" bounty ($100 in USDC, 50 paid places). It follows the locked
broadsheet concept from the 24 November entry — giant date masthead,
region chips, a UTC timeline, 13 illustrated cards, a numbered world
map, a numbered ALSO ON list, THE DAY IN NUMBERS, and a DATE CHECK
box. Every card carries a status badge (CONFIRMED / OFFICIAL / REPORTED /
CLAIM) and a source attribution; every story is numbered 1–33
consistently across the cards, the map and the list.

## The 13 illustrated stories

1. **Madrid, Spain (lead)** — Spain votes today in a snap general
   election; PP leads the polls at ~31%. Guardian, UPI.
2. **Taipei, Taiwan (lead)** — KMT wins the local elections 11–10;
   nuclear referendum passes 62%. Japan Times, France 24.
3. **Asadabad, Kunar, Afghanistan (lead)** — Blast beside a school
   kills 10 pupils, wounds about 110. AP, BBC.
4. **Shan State, Myanmar** — Airstrikes kill dozens, 21 at a wedding
   venue in Moe Bye. Guardian, BBC.
5. **Riyadh, Saudi Arabia** — Houthi cruise missile aimed at the
   capital intercepted. Straits Times, CBS.
6. **New York, USA** — Macy's 100th parade steps off after its
   first-ever postponement. USA Today, NBC.
7. **New York, USA** — Black Friday online sales hit a record $13.1bn;
   S&P 500 +1.6%. Reuters, Adobe.
8. **Kyiv, Ukraine** — Russia claims 1,246 drones downed overnight
   (CLAIM). Reuters, CBS.
9. **Gaza City** — Funerals held for two MSF watchmen; MSF staff
   killed in Gaza now 17. BBC, CBS.
10. **Los Angeles, USA** — M5.0 quake off Manhattan Beach, largest in
    ~12 years. Guardian, Le Monde.
11. **Lusail, Qatar** — Russell takes Qatar Grand Prix pole, 1:21.695.
    Reuters.
12. **Bologna, Italy** — Spain beat Great Britain 2-0 to reach the
    Davis Cup final. The Hindu.
13. **Manchester, England** — Brentford thrash Man Utd 4-0 in
    Pochettino's first game. TNT Sports.

## Also on Sunday (14–33)

Two more tankers hit mines near Hormuz; Netanyahu offers a rotating
premiership; Chess Game 4 is a fourth straight draw, 2–2; Karachi
building-collapse toll rises to 11; the USAF Cloud One platform is
hacked; the Falklands tribunal rejects Argentina's bid; Costa Rica bars
a UN rapporteur; a Gulf of Aden hijack ends with the crew safe; Iran
claims a drone downed over Hormuz; the UK pensions department confirms
a cyber-attack; delimitation changes 97 MPs' seats; Pant passes Stokes
for most WTC sixes; Japan plans ¥56.3tn of defence spending; Meituan
swings to a Q3 profit; Guinea-Bissau's junta delays elections to
November 2028; an IS attack kills 13 soldiers in Niger; Mashaba is
elected mayor of Johannesburg; Uganda will pull troops from Lubero;
DR Congo Ebola passes 12,000 cases; Kiir lifts the emergency in four
South Sudanese states.

## How it is drawn

`main.py` is pure Python 3.13 + Pillow. It draws the page with its own
flat editorial illustrations and writes a deterministic PNG (fixed
seed, no network, no clock) to `/output/entry.png` when that directory
exists, to `$MAKEFUN_OUTPUT_DIR/entry.png` when that is set, or to
`entry.png` next to the script otherwise — so two runs produce
identical bytes. Run it with:

```
python3 main.py
```

## License

MIT — see LICENSE. All 33 stories are dated Sunday 29 November 2026
and sourced from the outlets named on each card; the drawings are
original illustrations, not photographs.
