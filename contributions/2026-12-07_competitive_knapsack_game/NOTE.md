# Cycle #1378 — The Competitive Knapsack Game

- **Source:** [arXiv:2612.07629](https://arxiv.org/abs/2612.07629) (`cs.GT` / `cs.CC` / `cs.DS`)
- **Authors:** Ulrich Pferschy, Rosario Scatamacchia
- **Scope:** Exact rational (`fractions.Fraction`) game simulator over all $5 \times 16 = 80$ strategy profiles verifying Proposition `prop:noPNE` (0 Pure Nash Equilibria and exact deviation cycle at $c=9$), Proposition `th:twoPNE` (multiple distinct PNEs at $c=8$), and unbounded Price of Anarchy / Stability `PoA`, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_competitive_knapsack_game.py`](verify_competitive_knapsack_game.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`CompetitiveKnapsackGame.lean`](lean/CompetitiveKnapsackGame.lean)
