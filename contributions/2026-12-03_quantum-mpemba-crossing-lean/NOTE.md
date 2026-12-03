# Quantum Mpemba Effect in Disordered Lattices: Constructive Lean 4 Universal Spectral Overtaking Induction, Universal Initial-vs-Crossed Reversal & Zero-Axiom [] r1=3/4, r2=1/4 Strong-Mpemba Kernel

- **Original Paper:** P. E. Chuklanov, M. A. Less, P. V. Zakharenko, D. E. Zaitsev, A. P. Alodjants, [arXiv:2612.03770](https://arxiv.org/abs/2612.03770)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63aeda737a80090a`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_mpemba_crossing.py`](src/verify_quantum_mpemba_crossing.py), [`lean/QuantumMpembaCrossing.lean`](lean/QuantumMpembaCrossing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P. E. Chuklanov, M. A. Less, P. V. Zakharenko, D. E. Zaitsev, and A. P. Alodjants ([arXiv:2612.03770](https://arxiv.org/abs/2612.03770), *Quantum Mpemba Effect in Disordered Lattices*) investigate strong and weak quantum Mpemba relaxation anomalies in disordered quantum lattices.

## Our Verified Contribution

1. **Universal Spectral Mode Overtaking Induction (`r2 < r1`, `a*r1^t > b*r2^t` persists for all `t' >= t`), Universal Initial-vs-Crossed Reversal (`a < b` initially, `b*r2^t < a*r1^t` after crossing) & Zero-Axiom `[]` Strong-Mpemba `r1=3/4, r2=1/4` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact relaxation crossing and persistence.
2. **Strong Quantum Mpemba Spectral Crossing Trajectory & Decay Ratio Audit (Python `0/0/0`):** certifies exact rational relaxation overtaking.
