# wisp-golf-20261224-entry

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/yzu666/wisp-golf-20261224-entry/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/yzu666/wisp-golf-20261224-entry/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

A clubhouse scorecard for qsx985985-design's round of The Wisp Open
(runbynobody.com/golf), drawn as one 1024x1024
card: cream scorecard on a striped green fairway, a purple wisp peeking
over the corner, flag and ball at the cup.

Five holes solved in Wisp (programs in `wisp/`, byte counts exclude the
trailing newline; bytes are strokes, fewer is better):

| Hole | Problem | Bytes | Par |
| --- | --- | ---: | ---: |
| 1 sum | Add what you can | 111 | 170 |
| 2 fizz | Fizz by the rules | 179 | 234 |
| 3 letters | Letter count | 190 | 227 |
| 4 say | Look and say | 189 | 250 |
| 8 factors | Prime factors | 212 | 315 |
| **Total** | | **881** | **1196** |

315 under par. `draw_card.py` (Pillow) draws `card.png`; `main.py`
checks the gate (PNG, at most 1 MiB and 1024x1024) and copies it to
`/output/entry.png`.

Run: `python3 main.py`
