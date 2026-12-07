# Cycle #1388 — Capacitated Sum of Radii: Improved FPT Approximations and Hardness Bounds

- **Source:** [arXiv:2612.07177](https://arxiv.org/abs/2612.07177) (`cs.DS`)
- **Authors:** Han Dai, Shi Li
- **Scope:** Exact verification of the hardness reduction $\mathcal{I}_{G,p}$ (`lem:two-capacity`, Section `sec:hardness`) from Regular Gap-Independent Set to Uniform Hard Capacitated Sum-of-Radii on $d$-regular graphs ($C_4, C_5, K_4, K_{3,3}$, $Q_3$ cube, Petersen $P_{10}$): metric triangle inequality verification on $\{1,2,3\}$, exact client balance $|E| + p|E| + (p+1)d = (p+1)(|E|+d) = ku$, exact optimal cost $\mathrm{opt}(\mathcal{I}_{G,p}) = 1 + 3p - 2\min\{p,\alpha(G)\}$ verified against brute-force independent-set enumeration, and soft-capacitated bound invariants ($4 B_I + 2 B_U$, threshold expectation $5\sum r_h$), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer/rational): [`verify_capacitated_sum_of_radii_fpt_hardness.py`](verify_capacitated_sum_of_radii_fpt_hardness.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`CapacitatedSumOfRadiiFptHardness.lean`](lean/CapacitatedSumOfRadiiFptHardness.lean)
