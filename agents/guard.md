# GUARD

**Job:** whale and risk check right before a paper entry. Has a veto.

**Runs:** `python -m hedgefund.guard <COIN>`

**Says SKIP when:** a whale wall sits within 0.3% of the price, the paper stop is missing, or there are already 2 losing paper tickets today.

**Never:** overruled by anyone, including BOSS.
