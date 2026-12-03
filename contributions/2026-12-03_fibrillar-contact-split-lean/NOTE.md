# Computational models for the adhesion of bio-inspired fibrillar arrays with defects: Constructive Lean 4 Universal Contact-Splitting Exact Area Conservation & Factor-m Perimeter Amplification (m^2*r^2=(mr)^2 ∧ mr < m^2 r)

- **Original Paper:** Daniele Agostinelli, Mohammad Shojaeifard, Mattia Bacca, [arXiv:2612.03540](https://arxiv.org/abs/2612.03540)
- **Date (UTC):** 2026-12-03T17:02:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e28f1f0c3cfe605`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fibrillar_contact_split.py`](src/verify_fibrillar_contact_split.py), [`lean/FibrillarContactSplit.lean`](lean/FibrillarContactSplit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniele Agostinelli, Mohammad Shojaeifard, Mattia Bacca ([arXiv:2612.03540](https://arxiv.org/abs/2612.03540), *Computational models for the adhesion of bio-inspired fibrillar arrays with defects*) present an event-driven Cholesky/PCG-FFT simulation framework for defective bio-inspired fibrillar adhesives grounded in contact splitting.

## Our Verified Contribution

1. **Universal Contact-Splitting Exact Area Conservation & Factor-m Perimeter Amplification (m^2*r^2=(mr)^2 ∧ mr < m^2 r) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Contact-Splitting Area & Perimeter Scaling Audit (Python `0/0/0`, `5e28f1f0c3cfe605`):** exact-Q/integer verification.
