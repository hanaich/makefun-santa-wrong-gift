# Santa's Funniest Excuse for the Wrong Gift

[![make.fun bounty](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/hanaich/makefun-santa-wrong-gift/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/hanaich/makefun-santa-wrong-gift/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard)

One funny English line in Santa's own cheerful, flustered voice, excusing
the wrong gift — with the twist saved for the last few words.

## The line (120 characters)

> Ho ho—sorry, kiddo! I read your list by starlight and 'a pony' looked like 'a phony,' so that horse is Blitzen in a wig.

## Why this one

- **Clearly Santa's excuse:** he misread the wish list — the wrong gift is
  explained in one breath, no setup paragraph needed.
- **His voice, not a generic joke:** "Ho ho—sorry, kiddo!" is cheerful and
  flustered, and reading by starlight puts him up on the sleigh.
- **Twist in the last words:** the pony/phony pun sets up a fake horse,
  then the final image — Blitzen in a wig — pays it off visually.
- **Every word earns its place:** 120 of the 200 allowed characters.

## Candidate shortlist

| # | Candidate | Verdict |
|---|-----------|---------|
| 1 | Ho ho—sorry, kiddo! I read your list by starlight and 'a pony' looked like 'a phony,' so that horse is Blitzen in a wig. | **Picked** — pun + visual reveal + Santa voice |
| 2 | Ho ho ho—blame Rudolph! His nose lit the wrong chimney, so your present's next door and your dad's now twirling in a tutu. | Funny, but Rudolph/wrong-chimney is a common trope |
| 3 | Forgive me! I sneezed down the chimney and the soot turned 'LEGO castle' into 'legal casserole.' | Neat pun, weaker Santa voice and image |
| 4 | Sorry, kiddo! The elves labeled 'naughty' and 'nice' in the same glitter, so enjoy your grandma's denture polish. | Good twist, elves-mislabel is well-worn |
| 5 | Sorry! The naughty list auto-corrected your name, so congratulations—you've inherited the neighbor's fruitcake and his regrets. | Fruitcake joke is familiar |
| 6 | Ho ho—oops! Mrs. Claus swapped my reading glasses for ornaments, so your 'toy train' arrived as my left boot. | Boot payoff is flat |
| 7 | My bad, ho ho! The elves' sorting app matched your 'drone' with Grandpa's hearing aid—now it only flies when he snores. | Twist lands late and needs parsing |
| 8 | Ho ho ho, my fault! Blitzen ate the address label, so your brother gets the dollhouse and you get his deodorant. | Mild payoff |

## Run

```sh
python3 -P -s main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```

The program asserts the gate (UTF-8, 1–200 characters, single line,
not only whitespace) before writing `entry.txt`.
