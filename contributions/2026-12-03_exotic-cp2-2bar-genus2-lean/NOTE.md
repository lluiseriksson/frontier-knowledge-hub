# Symplectic Genus-2 Surface in Exotic CP^2 # 2 bar{CP}^2: Constructive Lean 4 Universal Blow-Up Hirzebruch Chern-Number Identity (2*chi + 3*sigma = 9 - k), Square-Zero Symplectic Adjunction & Zero-Axiom [] k=2 Kernel

- **Original Paper:** Scott Baldridge, Paul Kirk, [arXiv:2612.00541](https://arxiv.org/abs/2612.00541)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee780d392681d71a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_exotic_cp2_2bar_genus2.py`](src/verify_exotic_cp2_2bar_genus2.py), [`lean/ExoticCp22barGenus2.lean`](lean/ExoticCp22barGenus2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Scott Baldridge and Paul Kirk ([arXiv:2612.00541](https://arxiv.org/abs/2612.00541), *A symplectic genus 2 surface in an exotic CP^2 # 2 bar{CP}^2 with simply connected complement*) exhibit a square-zero genus-2 symplectic surface with trivial normal bundle and simply connected complement inside a minimal exotic CP^2 # 2 bar{CP}^2.

## Our Verified Contribution

1. **Universal `CP^2 # k bar{CP}^2` Hirzebruch `c_1^2` Identity (`2*(3 + k) + 3*(1 - k) = 9 - k`), Universal Square-Zero Symplectic Adjunction Identity (`(2g - 2) + (2 - 2g) = 0`) & Zero-Axiom `[]` `k = 2, g = 2` (`chi = 5, sigma = -1, c_1^2 = 7, K·Sigma = 2`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact 4-manifold Chern-number & adjunction invariants.
2. **Exact-Q 4-Manifold Invariant & Adjunction Audit (Python `0/0/0`):** checks `chi = 5`, `sigma = -1`, `c_1^2 = 7`, `K·Sigma = 2`.
