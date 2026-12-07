# Sweep #15302 — Number of Ones in Mesh Friezes of Type E_7 (`arXiv:2612.06729`, Cycle #1300)

- **Date:** 2026-12-07
- **Paper:** *The number of ones in mesh friezes of type E_7*, `arXiv:2612.06729` (`math.RT`)
- **Contribution:** [#14304 — `contributions/2026-12-07_faber_nazemian_e7_mesh_friezes/NOTE.md`](../contributions/2026-12-07_faber_nazemian_e7_mesh_friezes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15332` | **Lemma ID:** `LEM-2026-12-07-333316659`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`279/279` exact-Q checks, SHA-256 `62b14722...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `62b14722`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 279 exact integer mesh-relation checks across D_4, D_5, D_6, and E_7 Dynkin quivers, including exact divisibility at every knitting step.
Confirmed D_4^nu constant frieze, D_5^nu 5-column period with NO=1, D_6 period-2 frieze, and NO(F) in {1, 3, 7} for sampled E_7 seeds.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving exact D_4^nu, D_5^nu, D_6, and E_7 mesh step recurrences and NO(F) invariants.
