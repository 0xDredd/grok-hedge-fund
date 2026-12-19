# Grok Hedge Fund

A 9-bot "personal hedge fund" for Grok Bot, packaged as agent instructions plus small read-only Python tools.

The idea: some coins repeat Bitcoin's moves a few minutes later. The fund measures that delay (the "echo") for 48 Hyperliquid coins with a cross-correlation of 1-minute returns, checks whether it holds day after day, and turns it into paper tickets.

> **Not financial advice. Not a trading bot.**
> This repository never signs, never sends orders and never asks for a private key.
> Every tool here only reads public market data and writes to a local paper journal.
> Results shown in posts about this fund (including the $96 night) are **simulated**. A lag that existed yesterday may be gone today. Perpetual futures with leverage can lose more than you expect. Use at your own risk.

## The 9 bots

| Bot | File | Role |
| --- | --- | --- |
| BOSS | `agents/boss.md` | Grok. Routes messages between the 8 agents |
| HUNTER | `agents/hunter.md` | Scans 48 coins vs BTC |
| ORACLE | `agents/oracle.md` | Measures the lag in minutes |
| MINER | `agents/miner.md` | Checks the lag held on previous days |
| GUARD | `agents/guard.md` | Whale check, veto |
| JUDGE | `agents/judge.md` | Bull vs bear trial, veto |
| BANKER | `agents/banker.md` | Paper sizing |
| SNIPER | `agents/sniper.md` | Paper entry after a BTC move |
| SCRIBE | `agents/scribe.md` | Journal |

## Quick start

```bash
pip install -r requirements.txt && pip install -e .
python -m hedgefund.scan --top 10     # which coins echo BTC, and how late
python -m hedgefund.lag SOL           # lag profile 0..60 min for one coin
python -m hedgefund.history SOL       # does it hold day after day?
python -m hedgefund.guard SOL         # whale wall check
```

Measure it yourself: the scripts print whatever the market shows today, including "no clean echo".

## License

MIT. Provided as is, with no warranty of any kind.
