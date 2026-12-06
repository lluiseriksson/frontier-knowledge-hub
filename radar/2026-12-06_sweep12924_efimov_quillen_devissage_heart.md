# Sweep #12924 — Efimov (arXiv:2505.13260): Quillen's Devissage Theorem via Barwick's Theorem of the Heart (`arXiv:2505.13260`, Cycle #1147)

- **Date:** 2026-12-06
- **Paper:** *Some remarks on Quillen's Devissage theorem*, `arXiv:2505.13260` (`math.KT`)
- **Contribution:** [#12061 — `contributions/2026-12-06_efimov_quillen_devissage_heart/NOTE.md`](../contributions/2026-12-06_efimov_quillen_devissage_heart/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12954` | **Lemma ID:** `LEM-2026-12-06-333316506`
- **Verification:** **CLEAN PASS** — verify_efimov_quillen_devissage_heart.py PASS 26/26 + EfimovQuillenDevissageHeart.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `fbbe5c32b1e9b934ff6bf24bf7628604f3282c15cbc4739386df01fa3a653fab`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Efimov K-theory rank cancellation K_n(B) + K_n(A) = 2*K_n(B) => K_n(A) = K_n(B) via Barwick's theorem of the heart across ranks 1..10.
Checked explicit nilpotent k[t]/(t^2) pair subquotient complexes (im(t), X, X/im(t)) and acyclic Cone((V,0) -> (V,V)) under the forgetful functor q.
Formalized 20 constructive Lean 4.36.0 theorems proving dg Devissage cancellation, semi-orthogonal additivity, quasi-abelian Euler balance, and finite filtration telescoping.
