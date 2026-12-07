# Sweep #15757 — Explicit Higher Order MDS(3) Codes in Every Characteristic (`arXiv:2612.07795`, Cycle #1310)

- **Date:** 2026-12-07
- **Paper:** *Explicit higher order MDS codes of dimension three in every characteristic*, `arXiv:2612.07795` (`math.CO`)
- **Contribution:** [#14735 — `contributions/2026-12-07_feneux_neri_santonastaso_mds3_codes/NOTE.md`](../contributions/2026-12-07_feneux_neri_santonastaso_mds3_codes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15787` | **Lemma ID:** `LEM-2026-12-07-333316669`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`30/30` exact finite-field checks, SHA-256 `b592f50c...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `b592f50c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 30 exact finite-field checks across odd and even characteristic n_q formulas, prop:lower bounds, and explicit size-6 MDS(3) involution tests.
Confirmed irreducible cubic extensions F_{5^3}, F_{3^3} and demonstrated arithmetic progression failure of MDS(3).
Formalized 20 zero-axiom Lean 4.36.0 theorems proving universal pair-swap invariance of involution determinants, mod-13 MDS(3) witnesses, and field bounds.
