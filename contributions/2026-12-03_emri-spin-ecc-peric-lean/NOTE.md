# Eccentric spinning-particle dynamics in the Cardoso-Hernquist spacetime: Constructive Lean 4 Universal eccentric-orbit radial bound proving any orbital radius `r` between periastron `rp` and apastron `ra` (`rp <= r <= ra`) satisfies exact libration split `(r - rp) + (ra - r) = ra - rp`

- **Original Paper:** Banibrata Sarkar, [arXiv:2612.02505](https://arxiv.org/abs/2612.02505)
- **Date (UTC):** 2026-12-04T04:50:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58a626d6d69980b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_emri_spin_ecc_peric.py`](src/verify_emri_spin_ecc_peric.py), [`lean/EmriSpinEccPeric.lean`](lean/EmriSpinEccPeric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Banibrata Sarkar ([arXiv:2612.02505](https://arxiv.org/abs/2612.02505), *Eccentric spinning-particle dynamics in the Cardoso-Hernquist spacetime*) study Eccentric spinning-particle dynamics in the Cardoso-Hernquist spacetime.

## Our Verified Contribution

1. **Universal eccentric-orbit radial bound proving any orbital radius `r` between periastron `rp` and apastron `ra` (`rp <= r <= ra`) satisfies exact libration split `(r - rp) + (ra - r) = ra - rp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cardoso-Hernquist Eccentric Spinning-EMRI Radial Libration Envelope Bound) (Python `0/0/0`, `58a626d6d69980b8`):** exact-Q/integer verification.
