# Cycle #1350 — Decagon Pairs and an Improved Upper Bound for Thrackleable Graphs

- **Source:** [arXiv:2612.06932](https://arxiv.org/abs/2612.06932) (`math.CO` / `cs.CG`)
- **Author:** Xidan Song
- **Scope:** Exact integer & rational verification of the improved thrackleable edge bound $m \le \lfloor(87n - 90)/70\rfloor$ ($n \ge 6$), bipartite improvement $\lfloor(87n - 180)/70\rfloor$ ($n \ge 11$), Euler/decagon-pair discharging inequality $s(G) \ge 70m - 87n + 90\chi$ (`thm:main`) on $T = \Theta(2, 8, 8)$ chains, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer/`Fraction`): [`verify_thrackle_decagon_pairs_bound.py`](verify_thrackle_decagon_pairs_bound.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ThrackleDecagonPairsBound.lean`](lean/ThrackleDecagonPairsBound.lean)
