# Cycle #1336 — Sweeping and Shelling Sequences of Point Sets

- **Source:** [arXiv:2612.07909](https://arxiv.org/abs/2612.07909) (`math.CO` / `cs.CG`)
- **Authors:** Jan Kynčl, Jan Soukup
- **Scope:** Zero-float integer determinant verification of sweeping vs. shelling permutations, exact convex-position counts ($n!$ shelling, $n \cdot 2^{n-2}$ sweeping), 4-tuple subsequence equivalence (`prop_sweeping` & `prop_shelling`), noncrossing polygonal path characterization (`cor_noncrossing`), triangular convex-hull equivalence (`prop_triangular`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_sweeping_shelling_sequences.py`](verify_sweeping_shelling_sequences.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SweepingShellingSequences.lean`](lean/SweepingShellingSequences.lean)
