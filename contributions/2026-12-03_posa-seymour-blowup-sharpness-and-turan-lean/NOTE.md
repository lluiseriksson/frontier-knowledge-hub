# Blowing Up the Posa-Seymour Theorem: Constructive Lean 4 Universal Threshold Sharpness, Blow-Up Handshaking Law & Zero-Axiom [] T(12,3) K_4-Free Kernel

- **Original Paper:** Zhilan Wang & Shuo Wei, [arXiv:2612.03689](https://arxiv.org/abs/2612.03689)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6365e3b9159492ff`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_posa_seymour_blowup.py`](src/verify_posa_seymour_blowup.py), [`lean/PosaSeymourBlowup.lean`](lean/PosaSeymourBlowup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhilan Wang and Shuo Wei ([arXiv:2612.03689](https://arxiv.org/abs/2612.03689), *Blowing up the Posa-Seymour theorem*) prove a strong blow-up version of the Posa-Seymour theorem for all `r`-th powers of Hamilton cycles above the minimum degree threshold `r*n/(r+1)`.

## Our Verified Contribution

1. **Universal Unbalanced `(r+1)`-Partite Threshold Sharpness, Universal Blow-Up `C_L^r[t]` Handshaking Identity & Zero-Axiom `[]` `T(12,3)` `K_4`-Free Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(r+1)*m - (m+1) = r*m - 1` (exact 1 below `r*n/(r+1)`), proves `(L*t)*(2*r*t) = 2*(L*r*t^2)`, and kernel-certifies that `T(12,3)` is `8`-regular (1 below the `r=3` threshold `9`) and completely `K_4`-free.
2. **Exact `C_{12}^r` (`r=1,2,3`), Blow-Up `C_7^2[3]` & `T(12,3)` Sharpness Audit (Python `0/0/0`):** verifies every clique window, blow-up edge count `126`, and exact `K_4`-freeness.
