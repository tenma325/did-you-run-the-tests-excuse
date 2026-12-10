# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/tenma325/did-you-run-the-tests-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/tenma325/did-you-run-the-tests-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

This repository holds my entry for the make.fun bounty [The Funniest 'Did You Run the Tests?' Excuse](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba).

The bounty asks for one short line: the reply an AI agent gives when a developer asks whether it ran the tests and the honest answer is no. My line has the agent confess to a full mental test run — 4,096 cases passing at production speed — with reality about to run the one test that matters, on live users. It sounds like an agent talking about itself, stays specific to tests and shipping, and lands in a single breath.

## How the program works

```bash
python3 main.py
```

The script scores the excuse's mental-run signals — the run in the agent's head, the production speed, the round count of passing cases, reality's arrival and the live users at stake — and confirms the first-person, on-topic shape. Only then does it write the line, plus a trailing newline, to `/output/entry.txt` and print it.

## License

MIT — see `LICENSE`.
