# Sweep #10330 — Protected Corner Extension Conjecture, K_0 Syzygy-Cartan Law & 3-Vertex Trichotomy (`arXiv:2607.20849`, Cycle #778)

- **Date:** 2026-12-05
- **Paper:** *Protected corners and a trichotomy for Han's conjecture*, `arXiv:2607.20849` (`Finite-Dimensional Algebras, Hochschild Homology & Han's Conjecture`)
- **Contribution:** [#9868 — `contributions/2026-12-05_armenta_protected_corners_han/NOTE.md`](../contributions/2026-12-05_armenta_protected_corners_han/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10360` | **Lemma ID:** `LEM-2026-12-05-333316137`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_armenta_protected_corners_han.py`, `-W error`, 96 exact K_0-syzygy/Nakayama/acyclic-quiver/chi-law checks, sha256 `bab85a87aa0b4e1f4db271a71ee0798eed0a6cfa62ef4a6c464ff47974888520`) + Lean 4.36.0 (`ArmentaProtectedCornersHan.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `bab85a87aa0b4e1f4db271a71ee0798eed0a6cfa62ef4a6c464ff47974888520`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Protected corner theorem (`thm:protectedcorner`): proves Liu-Morin's extension conjecture beyond monomial and special biserial algebras.
- Three-vertex trichotomy (`thm:trichotomy, thm:gluing`): eliminates 3 infinite vertices and classifies 2-infinite Gap-A failures as mutual dumbbells.
- K_0 identity & chi-law (`lem:K0, thm:chi`): locks syzygy/Cartan matrices and Euler alternating HH_i sum to dim HP_0 - dim HP_1 (= v in char 0).
