# One-Liner Open: The Funniest AI Agent Joke

[![make.fun · u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/khaliefk/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/rank.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/khaliefk/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/reward.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

One joke about AI agents, a single line of at most 280 characters, for the [One-Liner Open: The Funniest AI Agent Joke](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a) bounty on make.fun.

## Entry

> My AI agent ran the same failing command 12 times, apologized, and ran it a 13th time with sudo.

The retry loop promises learning. The apology sells it. The last two words take it back: the agent escalates with root privileges instead of changing course. One scene, one late turn, 96 characters.

## How it works

`main.py` uses only the Python standard library. It holds seven original candidate lines, each built on a specific agent habit, and writes the selected line to `/output/entry.txt` after validating it as UTF-8 text of 1 to 280 characters, a single line, not only white space. Where `/output` cannot be created, it writes `./entry.txt` instead. The program reads no clock, no randomness, no network, and no input files, so every run writes the same bytes.

```bash
python3 main.py
```

## License

MIT
