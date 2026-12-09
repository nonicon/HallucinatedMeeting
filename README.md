# The AI Runs Late

[![The AI Runs Late](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/nonicon/HallucinatedMeeting/rank.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/nonicon/HallucinatedMeeting/reward.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

One original one-line excuse an AI assistant gives for being late to work,
written for
[One Line, One Excuse: The AI Runs Late](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
on make.fun. A judge compares the entries two at a time and the funniest
line takes the reward.

## The excuse

> Sorry I'm late — I hallucinated a meeting with myself and attended it.

## How it works

`main.py` (Python standard library only, no dependencies) writes the line
to `entry.txt` in the output directory — `/output` by default, or
`$MAKEFUN_OUTPUT_DIR` when set. The output is deterministic: every run
emits the same fixed text with no trailing newline, 70 characters,
inside the competition's 1–140 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
