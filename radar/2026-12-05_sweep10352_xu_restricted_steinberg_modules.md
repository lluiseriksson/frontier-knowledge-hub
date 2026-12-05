# Sweep #10352 — Restricted Steinberg Modules, Unimodular Apartment Generation and Partial Borel-Serre Homology (`arXiv:2607.03642`, Cycle #800)

- **Date:** 2026-12-05
- **Paper:** *Presenting restricted Steinberg modules of general linear groups*, `arXiv:2607.03642` (`Steinberg Modules, Borel-Serre Compactifications & Arithmetic Cohomology`)
- **Contribution:** [#9890 — `contributions/2026-12-05_xu_restricted_steinberg_modules/NOTE.md`](../contributions/2026-12-05_xu_restricted_steinberg_modules/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10382` | **Lemma ID:** `LEM-2026-12-05-333316159`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_xu_restricted_steinberg.py`, `-W error`, 18 exact Ash-Rudolph-cyclic/unimodular-line-avoidance checks, sha256 `b4bd8383e1ba9ae1722daad72bc4758ac62aa51f14fbfa6284c191cd3fc1de76`) + Lean 4.36.0 (`XuRestrictedSteinberg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b4bd8383e1ba9ae1722daad72bc4758ac62aa51f14fbfa6284c191cd3fc1de76`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Partial Borel-Serre duality: extends Borel-Serre dualizing comparison from full cusps to local linear-algebraic cusp restrictions at finite places.
- Unimodular apartment generation: proves R-unimodular tuples avoiding S mod I or T mod J still generate ^S St_n(F) and _T St_n(F) over PIDs/semi-local localizations R.
- Bykovskii & Koszul presentations: relates circuit/Orlik-Solomon presentations, Whitney homology resolutions, and Steinberg VB-algebra Koszulity for Sharifi conjectures.
