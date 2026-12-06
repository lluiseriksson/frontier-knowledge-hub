# Sweep #10834 — Geometric Solomon-Tits Wedges in E^n, H^n, S^n & Polytope/Lee-Szczarba Presentations (`arXiv:2605.00541`, Cycle #837)

- **Date:** 2026-12-05
- **Paper:** *Scissors automorphism groups II: Solomon-Tits theorems*, `arXiv:2605.00541` (`Scissors Congruence K-Theory, Tits Complexes & Steinberg Modules`)
- **Contribution:** [#10285 — `contributions/2026-12-05_klmms_scissors_solomon_tits/NOTE.md`](../contributions/2026-12-05_klmms_scissors_solomon_tits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10864` | **Lemma ID:** `LEM-2026-12-05-333316196`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_klmms_scissors_solomon_tits.py`, `-W error`, 117 exact Zaslavsky-arrangement/spherical-orthog checks, sha256 `70ee7d2ca1d33fd83cfc10b2b69b33a93842eba416363fe7e931b568a3ff6321`) + Lean 4.36.0 (`KlmmsScissorsSolomonTits.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `70ee7d2ca1d33fd83cfc10b2b69b33a93842eba416363fe7e931b568a3ff6321`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Point-generated Solomon-Tits (Theorem A): ST^L(X^n) is homotopy equivalent to a wedge of n-spheres with H_n ~= Ls^L(X^n) (Lee-Szczarba presentation).
- Hyperplane-generated polytope theorem (Theorem B): PT^L(X^n) ~= V S^n with H_n ~= Pt^L(X^n) for admissible geodesic subspace collections L.
- Scissors congruence K-theory bridge: inputs PT^L(X^n)^{-TX^n}_{hG} into Zakharevich K(X_G^L) and BAut(P) homological stability.
