# Sweep #15758 — Binary Codes from Kloosterman Sum Congruences (`arXiv:2612.07669`, Cycle #1311)

- **Date:** 2026-12-07
- **Paper:** *Record-Breaking Binary Codes From Kloosterman Sums*, `arXiv:2612.07669` (`cs.IT`)
- **Contribution:** [#14736 — `contributions/2026-12-07_li_li_sun_kloosterman_codes/NOTE.md`](../contributions/2026-12-07_li_li_sun_kloosterman_codes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15788` | **Lemma ID:** `LEM-2026-12-07-333316670`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`45/45` exact F_{256} checks, SHA-256 `f2c23c5f...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `f2c23c5f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact F_{256} cosets of size 51 from ex:blocks and verified mod-16 kappa congruences & mod-4 Hamming weight congruences.
Checked exact Weil bounds |K(eta,a,b)| <= 32 for nonzero (a,b) and sum -1 at b=0.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving universal kappa-weight difference identities, mod-16->mod-4 reductions, and dimension bounds.
