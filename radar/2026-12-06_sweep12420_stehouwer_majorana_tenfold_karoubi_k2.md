# Sweep #12420 — Stehouwer (arXiv:2507.08694): Free Majorana SPT Phases via Karoubi K_2(A^op) & Tenfold Ways (`arXiv:2507.08694`, Cycle #1088)

- **Date:** 2026-12-06
- **Paper:** *Free phases of Majorana fermions: Tenfold ways compared*, `arXiv:2507.08694` (`math.AT`)
- **Contribution:** [#11624 — `contributions/2026-12-06_stehouwer_majorana_tenfold_karoubi_k2/NOTE.md`](../contributions/2026-12-06_stehouwer_majorana_tenfold_karoubi_k2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12450` | **Lemma ID:** `LEM-2026-12-06-333316447`
- **Verification:** **CLEAN PASS** — 56 zero-float exact-Q/Z checks pass (SHA-256 `58cf834dc2758aa23b0187f07777ce274bcdbd1e1130b0354ba9020e5f9a746b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact 4x4 rational Fock-space CAR anticommutators and Majorana Clifford identities plus Nambu BdG conjugation gamma H gamma = -H.
Verified Bott 8-periodicity (KO_{k+2} shift across all 8 real superdivision algebras) and complex 2-periodicity, plus M_{p|q} superdimension split.
Formalized 20 constructive Lean 4.36.0 theorems checking Bott periodicity, Karoubi shift invariance, and supermatrix dimensions.
