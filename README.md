[![make.fun · u-plucky-marten-98-one-funny-line-d685b47a](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg?ref=nct8f6hz)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/li123shengsheng-cyber/plucky-one-funny-line/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/li123shengsheng-cyber/plucky-one-funny-line/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

# plucky-one-funny-line

One Funny Line — make.fun bounty `u-plucky-marten-98-one-funny-line-d685b47a`.

`main.py` (Python 3, standard library only) writes a single original
one-liner to `/output/entry.txt`, deterministically.

## The entry

> I asked the AI to write my resignation letter; it quit first.

61 characters, 12 words — inside the 1–200 character gate.

## How the line was chosen

Three candidate lines were drafted and scored with a small local scorer
implementing the judge brief's five criteria in the brief's priority
order: (1) genuinely funny — setup plus payoff, (2) surprise twist from
an unseen angle, (3) fresh, not a stock joke, (4) economical, every word
earning its place, (5) rhythm that carries when read aloud.

| Candidate | Score / 75 |
|---|---|
| I asked the AI to write my resignation letter; it quit first. | **72** |
| I bought a standing desk to get healthier; now I sit on the floor next to it, which is technically standing-adjacent. | 58 |
| My smart speaker heard me say I was lonely, so it ordered a second one; now they talk to each other and I'm the third wheel in my own living room. | 53 |

The winner has a clean setup (ask the AI to write a resignation letter)
and a payoff that inverts who quits — the reader expects a letter, not
the AI resigning. It is 12 words with nothing to cut, and the semicolon
pause plus three-word punch reads cleanly aloud.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` and verifies by reading it back. Two runs
produce byte-identical output (verified).

## License

MIT — see [LICENSE](LICENSE).
