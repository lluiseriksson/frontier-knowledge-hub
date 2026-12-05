# Sweep #10338 — Projective, BP Gorenstein Projective and PA Gorenstein Homological Theory for Heaps of Modules (`arXiv:2607.18328`, Cycle #786)

- **Date:** 2026-12-05
- **Paper:** *Heaps of modules: homological aspects*, `arXiv:2607.18328` (`Homological Algebra, Trusses & Heaps of Modules`)
- **Contribution:** [#9876 — `contributions/2026-12-05_heaps_modules_trusses/NOTE.md`](../contributions/2026-12-05_heaps_modules_trusses/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10368` | **Lemma ID:** `LEM-2026-12-05-333316145`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_heaps_modules_trusses.py`, `-W error`, 949 exact ternary-Malcev-heap/truss/retract-functor checks, sha256 `4d238df39ccb01d173998cdf3afd3dd87d5e6b6e26e657929d7dd32276ae1570`) + Lean 4.36.0 (`HeapsModulesTrusses.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4d238df39ccb01d173998cdf3afd3dd87d5e6b6e26e657929d7dd32276ae1570`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Projective heaps via retracts: characterizes projective T-module heaps via G_e(P), coproduct summands of free heaps, and splitting of T-HMod short exact sequences.
- BP Gorenstein dimension without zero object: circumvents absence of a zero object via basepoint-compatible TH-complexes matching R(T)-Gorenstein projective dimension.
- PA Gorenstein equivalence: proves a unital truss T is PA Gorenstein iff its universal ring extension R(T) is an Iwanaga-Gorenstein ring.
