# Sweep #13873 — Ohara (arXiv:2502.15191): Hopfological Invariants, Tame Subextensions & Degree Shifts (`arXiv:2502.15191`, Cycle #1206)

- **Date:** 2026-12-06
- **Paper:** *Hopfological invariants for tame subextensions*, `arXiv:2502.15191` (`math.KT`)
- **Contribution:** [#12960 — `contributions/2026-12-06_ohara_hopfological_invariants_tame_subextensions/NOTE.md`](../contributions/2026-12-06_ohara_hopfological_invariants_tame_subextensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13903` | **Lemma ID:** `LEM-2026-12-06-333316565`
- **Verification:** **CLEAN PASS** — verify_ohara_hopfological_invariants_tame_subextensions.py PASS 229/229 + OharaHopfologicalTameSubextensions.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `f151d3785bb93b93b27b75a70d120d2885dcfce6f8b304daf5e42d16c2e86d42`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified left-integral invariance g*Lambda = Lambda and Lambda^2 = m*Lambda across C_m (2<=m<=12), confirming exact F_p separator existence iff p nmid m.
Checked smash-product dimension identity rank(S # A) = rank(End_R(S)) = m^2 and degree +1 alternating Euler sum conservation.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving wild mod-p integral nilpotency, tame coprime trace invertibility, smash-product rank identities, and invariant submodule rank bounds.
