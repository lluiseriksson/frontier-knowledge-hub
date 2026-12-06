# Sweep #11407 — Homological Milnor-Witt Cycle Modules and Borel-Moore Chow-Witt Groups over General Bases (`arXiv:2512.09876`, Cycle #965)

- **Date:** 2026-12-06
- **Paper:** *Homological Milnor-Witt modules and Chow-Witt groups over general bases*, `arXiv:2512.09876` (`Motivic Cohomology, Quadratic Forms & Intersection Theory`)
- **Contribution:** [#10745 — `contributions/2026-12-06_deglise_feld_jin_milnor_witt_modules/NOTE.md`](../contributions/2026-12-06_deglise_feld_jin_milnor_witt_modules/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11437` | **Lemma ID:** `LEM-2026-12-06-333316324`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_deglise_feld_jin_milnor_witt_modules.py`, `-W error`, 740 exact GW(F_p) ring multiplication, sigma^2=-2*sigma, forgetful rank & pinning duality checks, sha256 `024b0c16b3b09e752a1d5967ed5b3e0489419935797fd299854e13ca1e4245fa`) + Lean 4.36.0 (`DegliseFeldJinMilnorWittModules.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `024b0c16b3b09e752a1d5967ed5b3e0489419935797fd299854e13ca1e4245fa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Homological MW-Modules & Pinnings (Sections 1-3): extends Rost and Feld cycle modules beyond fields and char != 2 with proper pushforward, Gysin maps, and cdh-descent.
- Singular Chow-Witt Groups & Bloch Formulas (Main Applications): proves canonical Borel-Moore duality, SH(S)-representability over 1-dim bases, and comparison maps CH~_p -> CH_p.
