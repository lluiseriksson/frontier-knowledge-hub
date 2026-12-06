# Sweep #13402 — Shen (arXiv:2504.12402): Saito Minimal Exponents, Higher Du Bois Singularities & K-Regularity (`arXiv:2504.12402`, Cycle #1180)

- **Date:** 2026-12-06
- **Paper:** *On Higher Du Bois Singularities and K-Regularity*, `arXiv:2504.12402` (`math.AG`)
- **Contribution:** [#12514 — `contributions/2026-12-06_shen_higher_du_bois_k_regularity/NOTE.md`](../contributions/2026-12-06_shen_higher_du_bois_k_regularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13432` | **Lemma ID:** `LEM-2026-12-06-333316539`
- **Verification:** **CLEAN PASS** — verify_shen_higher_du_bois_k_regularity.py PASS 391/391 + ShenHigherDuBoisKReg.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `e112aea9c510a41dc3fb6b52ab1fcb328108b7e02b6f28e779ac0e78c786d550`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Computed exact rational Saito minimal exponent thresholds verifying Weibel's x^2+y^3+z^7=0 (alpha_tilde=41/42) is K_{-2}-regular but not K_{-1}-regular, whereas E_8 (31/30) is K_0-regular but not K_1-regular.
Verified pre-m-Du Bois non-regularity obstructions t >= max(s+1, d-2m-2+s) (general) and max(1, d-2m-2) (affine) along with CHWW hypercohomology shift i-p >= -m+1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving integer ceiling-half inequalities, cleared-denominator K_m-regularity predicates, pre-m-Du Bois monotonicity bounds, and index-shift lemmas.
