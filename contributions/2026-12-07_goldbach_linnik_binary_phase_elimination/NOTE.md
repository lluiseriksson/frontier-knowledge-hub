# Cycle #1342 — Goldbach–Linnik and Binary Hua–Goldbach Problems with Almost Equal Primes under GRH

- **Source:** [arXiv:2612.07562](https://arxiv.org/abs/2612.07562) (`math.NT`)
- **Authors:** Hao Yu
- **Scope:** Zero-float exact rational verification of Lemma `lem:lacunary` ($\|2x - \psi\| + \|x - \psi\| \ge \|x\|$) and dyadic bit-agreement implication, Theorem `thm:hua-gl` exponent $\delta_k(\theta)$ branch cutoffs, exact Mersenne singular-series factors $\mathfrak{S}(2(2^d - 1))$, explicit $K=5$ Goldbach–Linnik decompositions, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_goldbach_linnik_binary_phase_elimination.py`](verify_goldbach_linnik_binary_phase_elimination.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`GoldbachLinnikBinaryPhase.lean`](lean/GoldbachLinnikBinaryPhase.lean)
