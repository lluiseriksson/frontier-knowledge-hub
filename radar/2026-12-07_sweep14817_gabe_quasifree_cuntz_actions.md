# Sweep #14817 — Quasi-Free Cuntz Algebra Actions (`arXiv:2407.12059`, Cycle #1260)

- **Date:** 2026-12-07
- **Paper:** *Classification of quasi-free compact group actions on Cuntz algebras*, `arXiv:2407.12059` (`math.OA`)
- **Contribution:** [#13854 — `contributions/2026-12-07_gabe_quasifree_cuntz_actions/NOTE.md`](../contributions/2026-12-07_gabe_quasifree_cuntz_actions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14847` | **Lemma ID:** `LEM-2026-12-07-333316619`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`27/27` checks across R(C_5), R(S_3), R(D_4/Q_8), SHA-256 `48699c51...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `48699c51`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed explicit C_5 unit u = -1+s+s^4 (inverse v = -1+s^2+s^3) proving v^2(1-[s+s^4]) = 1-[s^2+s^3] in R(C_5) -> conjugate actions on O_2.
Distinguished 3D C_5 reps s+s^2+s^4 (Z[zeta_5] norm 11) vs 1+s+s^4 (norm 1) and verified R(S_3) exact unit group size 4 and D_4/Q_8 Fock saturation.
Formalized 20 zero-axiom Lean 4.36.0 theorems certifying C_5 associatedness, Cuntz rank invariance under R(G)^x augmentation, and unit classification.
