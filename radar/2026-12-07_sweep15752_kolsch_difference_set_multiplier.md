# Sweep #15752 — Abelian Difference Sets Disproving Multiplier Conjecture (`arXiv:2612.07668`, Cycle #1305)

- **Date:** 2026-12-07
- **Paper:** *A new family of abelian difference sets disproving the multiplier conjecture*, `arXiv:2612.07668` (`math.CO`)
- **Contribution:** [#14730 — `contributions/2026-12-07_kolsch_difference_set_multiplier/NOTE.md`](../contributions/2026-12-07_kolsch_difference_set_multiplier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15782` | **Lemma ID:** `LEM-2026-12-07-333316664`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`273/273` exact checks, SHA-256 `a76eaa4f...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `a76eaa4f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Explicitly built R in C_255 and D of size 192 in F_3^2 x C_85, checking all 764 nonzero differences equal 48.
Verified directly over all 765 group translates that ell=2 (dividing n=144, coprime to v=765) is NOT a multiplier while s=16 === 1 (mod 5) IS a multiplier.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving design identities, coprime non-multiplier congruences for r=2 (ell=2) and r=3 (ell=13), and offset counts.
