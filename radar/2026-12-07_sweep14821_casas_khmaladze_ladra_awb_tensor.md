# Sweep #14821 — AWB Non-Abelian Tensor Product (`arXiv:2407.09158`, Cycle #1264)

- **Date:** 2026-12-07
- **Paper:** *A non-abelian tensor product of algebras with bracket*, `arXiv:2407.09158` (`math.RA`)
- **Contribution:** [#13858 — `contributions/2026-12-07_casas_khmaladze_ladra_awb_tensor/NOTE.md`](../contributions/2026-12-07_casas_khmaladze_ladra_awb_tensor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14851` | **Lemma ID:** `LEM-2026-12-07-333316623`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`9/9` checks over N_3/N_4 & RREF quotient dim=20, SHA-256 `98c34ecc...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `98c34ecc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact quotient N_3 boxtimes N_3 over F_1000003 modulo all 50 defining relations (RREF dim=20 from 36 generators) and verified AWB associativity and Leibniz axioms on all basis triples.
Checked 32 compatibility equations (Eq 2.11) on N_3 and N_4 upper-triangular AWBs and verified Prop 4.4 trivial-action quotient dim 4*2*2=16.
Formalized 20 zero-axiom Lean 4.36.0 theorems for Mat2/UT3 AWB identities, bracket antisymmetry, compatibility counts, and Prop 4.4 dimension formula.
