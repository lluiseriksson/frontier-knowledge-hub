# Sweep #13398 — Gregoric (arXiv:2504.16410): Even Periodization of Spectral Stacks & Filtered Prismatization (`arXiv:2504.16410`, Cycle #1176)

- **Date:** 2026-12-06
- **Paper:** *Even periodization of spectral stacks*, `arXiv:2504.16410` (`math.AG`)
- **Contribution:** [#12510 — `contributions/2026-12-06_gregoric_even_periodization_spectral_stacks/NOTE.md`](../contributions/2026-12-06_gregoric_even_periodization_spectral_stacks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13428` | **Lemma ID:** `LEM-2026-12-06-333316535`
- **Verification:** **CLEAN PASS** — verify_gregoric_even_periodization_spectral_stacks.py PASS 4948/4948 + GregoricEvenPeriodization.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `7a9c9dc67581b3af1dd8996a86192312d9a28104b3676dbd0363a50213115a9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified bigraded shearing (n, w) |-> (n+2w, w) preserves Koszul parity (-1)^{n1*n2} and exact Hahn-Raksit-Wilson double-speed weights 2*w.
Checked TMF/Weierstrass homogeneous identities c4^3 - c6^2 = 1728*Delta in degree 24 / weight 12 and strict scaling invariance of j = c4^3 / Delta under u in Q^x.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving shearing roundtrips, Koszul mod-2 parity invariance, Weierstrass discriminant factorization, and Bott periodicity weights.
