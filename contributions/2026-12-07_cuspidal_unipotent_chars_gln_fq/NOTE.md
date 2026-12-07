# Cycle #1343 — Cuspidal and Unipotent Characters of $\mathrm{GL}_n(\mathbb{F}_q)$

- **Source:** [arXiv:2612.06982](https://arxiv.org/abs/2612.06982) (`math.RT` / `math.GR` / `math.QA`)
- **Authors:** Naihuan Jing, Yu Wu
- **Scope:** Exact rational (`fractions.Fraction`, zero float) verification of Proposition 2 Frobenius power-sum scalar products $\langle p_\lambda(f), p_\lambda(f) \rangle$, unipotent character degrees $\chi^\lambda(1)$ dividing $|\mathrm{GL}_n(\mathbb{F}_q)|$, Steinberg degrees $q^{\binom{n}{2}}$, Witt/Möbius cuspidal character counts, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_cuspidal_unipotent_chars_gln_fq.py`](verify_cuspidal_unipotent_chars_gln_fq.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`CuspidalUnipotentCharsGlnFq.lean`](lean/CuspidalUnipotentCharsGlnFq.lean)
