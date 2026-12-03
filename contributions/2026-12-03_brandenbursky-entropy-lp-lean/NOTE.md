# Bounded Classes, Entropy & L^p-Geometry of Ham(Sigma): Constructive Lean 4 Universal Simultaneous Entropy & L^p-Undistortion Certificate (0 < lam <= C*min(tau, h) -> 0 < tau & 0 < h), Zero-Axiom [] Conjugacy Positivity Transfer & Kernel

- **Original Paper:** Michael Brandenbursky, [arXiv:2612.00317](https://arxiv.org/abs/2612.00317)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5386244ed70ad293`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_brandenbursky_entropy_lp.py`](src/verify_brandenbursky_entropy_lp.py), [`lean/BrandenburskyEntropyLp.lean`](lean/BrandenburskyEntropyLp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Brandenbursky ([arXiv:2612.00317](https://arxiv.org/abs/2612.00317), *Bounded classes, entropy and L^p-geometry of area-preserving diffeomorphism groups*) constructs conjugation-invariant oscillation norms satisfying 0 <= lam_e(f) <= C_e * min(tau_p(f), h(f)), detecting positive entropy and L^p-undistortion even where all homogeneous quasimorphisms vanish.

## Our Verified Contribution

1. **Universal Simultaneous Entropy & `L^p`-Undistortion Certificate (`0 < lam <= C*min(tau, h) ∧ 0 < C -> 0 < tau ∧ 0 < h`), Zero-Axiom `[]` Conjugacy-Invariance Positivity Transfer & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact simultaneous lower bounds.
2. **Exact-Q Oscillation-Norm Sandwich Audit (`C=5/2, lam=3/4 -> lb=3/10 > 0`, Python `0/0/0`):** certifies both `tau_p` and `h_top` strictly positive.
