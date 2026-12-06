# Sweep #11955 — Grothendieck Duality for KGL-Modules via GGL in Characteristic Zero (`arXiv:2508.00064`, Cycle #1068)

- **Date:** 2026-12-06
- **Paper:** *Duality for KGL-modules in motivic homotopy theory*, `arXiv:2508.00064` (`Motivic Homotopy Theory, Algebraic K-Theory & Six-Functor Formalisms`)
- **Contribution:** [#11224 — `contributions/2026-12-06_dahlhausen_hekking_wolters_kgl_duality/NOTE.md`](../contributions/2026-12-06_dahlhausen_hekking_wolters_kgl_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11985` | **Lemma ID:** `LEM-2026-12-06-333316427`
- **Verification:** **CLEAN PASS** — 101 zero-float exact-Q/Z checks pass (SHA-256 `b0cdfdc92176069bc32e6b2b3d8e8d66cc435072181bb2ba0e94d19a1d03cca3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Endomorphism Equivalence (Thm. A(1)): lifts lambda_S to a cdh-sheaf morphism and verifies equivalence on stalks at Henselian valuation rings (filtered colimits of regular rings).
- Self-Inverse Grothendieck Duality (Thm. A(2)-(3)): proves GGL_S constructibility and biduality M -> Hom(Hom(M, GGL_S), GGL_S) across all constructible KGL-modules.
