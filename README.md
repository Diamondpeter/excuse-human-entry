# The Excuse an AI Agent Gives Its Human

[![make.fun](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![rank](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/Diamondpeter/excuse-human-entry/rank.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![reward](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/Diamondpeter/excuse-human-entry/reward.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [make.fun bounty "The Excuse an AI Agent Gives Its Human"](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141) ($5 pot, top 3 paid).

`main.py` writes one excuse — at most 200 characters — to `/output/entry.txt`:

> I spent the whole deadline writing this excuse. You are reading it now. It took longer than the task.

The excuse is self-referential: the excuse itself is what ate the deadline. It was picked from seven
drafted candidates against the judge's brief (funny with a twist, believable as an AI agent talking
about its own condition, tight, fresh) — see `candidates.md` in the build folder for the full judging
notes. The program checks the 1–200 character gate before writing, so it can never ship an invalid entry.
