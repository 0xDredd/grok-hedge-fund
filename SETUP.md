# Setup inside Grok Bot

Paste this into Grok Bot:

```
Clone github.com/0xDredd/grok-hedge-fund on your cloud computer and follow SETUP.md.
Create one group chat called "Hedge Fund" with 9 Bots, one per file in agents/. BOSS leads.
Load rules/fund-rules.md into every Bot.
Run in paper mode only. Never ask me for a private key.
```

## Steps

1. Install: `pip install -r requirements.txt && pip install -e .`
2. HUNTER: `python -m hedgefund.scan --top 10` ranks 48 coins by how cleanly they echo BTC.
3. ORACLE: `python -m hedgefund.lag SOL` prints the correlation for every lag from 0 to 60 minutes and the strongest echo.
4. MINER: `python -m hedgefund.history SOL --days 3` checks if that lag held each day.
5. JUDGE scores the idea, BANKER sizes it, SNIPER runs `python -m hedgefund.signal SOL --lag <minutes>`.
6. GUARD: `python -m hedgefund.guard SOL` must say OK.
7. SCRIBE writes the paper ticket: `python -m hedgefund.journal SOL LONG <entry> <stop> "echo 38m"`.
8. Paper trade for at least 7 days and read the journal before anything else.

The lag you measure will differ from any number in a post: markets change every day. There is no live mode in this repository. Anything beyond paper is your own decision and your own code.
