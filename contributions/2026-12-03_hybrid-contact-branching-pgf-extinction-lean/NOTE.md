# Hybrid Contact-Branching Process: Constructive Lean 4 Universal Quadratic Galton-Watson PGF Extinction Factorization, Supercriticality Equivalence & Zero-Axiom [] Fixed-Point Kernel

- **Original Paper:** Pax Kivimae, Rinaldo B. Schinazi, [arXiv:2612.03986](https://arxiv.org/abs/2612.03986)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`acb052b8a7370012`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hybrid_contact_branching_pgf.py`](src/verify_hybrid_contact_branching_pgf.py), [`lean/HybridContactBranchingPGF.lean`](lean/HybridContactBranchingPGF.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pax Kivimae and Rinaldo B. Schinazi ([arXiv:2612.03986](https://arxiv.org/abs/2612.03986), *Notes on the Hybrid Contact-Branching Process*) study phase transitions, survival, and extinction behavior in hybrid contact-branching interacting particle systems.

## Our Verified Contribution

1. **Universal Quadratic Branching PGF Extinction Factorization `f(s) - s = (s - 1)*(p2*s - p0)`, Universal Supercriticality Equivalence `mu - 1 = p2 - p0` & Zero-Axiom `[]` Extinction Fixed-Point Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the cleared polynomial factorization yielding exact extinction probability `q = min(1, p0/p2)` and supercritical survival iff `p2 > p0`.
2. **4-Regime Quadratic PGF, 8-Step Monotone Extinction Iteration & Geometric Linear-Fractional PGF Audit (Python `0/0/0`):** certifies strict monotone convergence `f^{(k)}(0) < q*` and exact fixed points.
