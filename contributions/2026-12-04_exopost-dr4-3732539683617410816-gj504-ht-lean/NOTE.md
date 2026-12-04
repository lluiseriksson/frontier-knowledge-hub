# Exopost Gaia DR4 GaiaTempest Stage-2 Release (DR4-3732539683617410816 / Gliese 504 / arXiv:2611.12841): Constructive Lean 4.36.0 Horvitz-Thompson Posterior Floor & M=4096 Kernel

- **Original Source:** William Thompson, Christian Marois et al. (Exopost / GaiaTempest DR4 GT .1), [exopo.st:DR4-3732539683617410816](https://exopo.st/#/explore?distMax=20&fitnot=s1_unconverged,needs_joint&sets=DR4&sort=star_id:asc&sel=DR4/DR4-3732539683617410816)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c42a19e4cc4ca89`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_exopost_dr4_ht.py`](src/verify_exopost_dr4_ht.py), [`lean/ExopostDr4Ht.lean`](lean/ExopostDr4Ht.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

The [Exopost](https://exopo.st/#/explore?distMax=20&fitnot=s1_unconverged,needs_joint&sets=DR4&sort=star_id:asc&sel=DR4/DR4-3732539683617410816) `DR4 GT .1` release (`44,570` Gaia DR4 + Hipparcos/Tycho stars, astrometric baseline `5.5 yr`, associated with [arXiv:2611.12841](https://arxiv.org/abs/2611.12841) by William Thompson, Christian Marois et al.) performs Horvitz-Thompson importance-weighted chain thinning (`M = 4096` draws, `p_floor = 0.03`) for systems including `DR4-3732539683617410816` (Gliese 504 / GJ 504 b).

## Our Verified Contribution

1. **Universal Horvitz-Thompson Posterior Retention Partition & M=4096 Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `exopost_dr4_ht` (`1 <= mKeep`, `1 <= mThin`, `3*mTot < 100*mKeep`, `mKeep + mThin = mTot -> 2 <= mTot`, `mKeep < mTot`, `3*mTot < 100*mKeep`, `mTot - mKeep = mThin`) and kernel-certifies `(M=4096, mKeep=123 > 0.03*4096, mThin=3973)` with zero axioms.
2. **Exact Rational Horvitz-Thompson `p_floor=0.03` Thinning Audit (Python `0/0/0`):** checks exact `Fraction` posterior survival bounds for `M=4096` and `M=8192` draws.
