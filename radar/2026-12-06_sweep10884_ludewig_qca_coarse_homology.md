# Sweep #10884 — Quantum Cellular Automata QCA(X) = Q_0(X) as a Coarse Homology Theory & Higher GNVW K_0(Az) (`arXiv:2603.10501`, Cycle #887)

- **Date:** 2026-12-06
- **Paper:** *Quantum cellular automata are a coarse homology theory*, `arXiv:2603.10501` (`Quantum Cellular Automata, Bornological Coarse Homology & Azumaya Nets`)
- **Contribution:** [#10335 — `contributions/2026-12-06_ludewig_qca_coarse_homology/NOTE.md`](../contributions/2026-12-06_ludewig_qca_coarse_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10914` | **Lemma ID:** `LEM-2026-12-06-333316246`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ludewig_qca_coarse_homology.py`, `-W error`, 780 exact GNVW rational-index/Azumaya-tensor/coarse-entourage/Mayer-Vietoris checks, sha256 `36b42201bb8c4c050d52a175029f3d2ac17076dc1156b28e105ca1bec6506591`) + Lean 4.36.0 (`LudewigQcaCoarseHomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `36b42201bb8c4c050d52a175029f3d2ac17076dc1156b28e105ca1bec6506591`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- QCA as coarse homology degree 0 (Main Theorem): builds Q(X) via Azumaya nets Az(X) satisfying coarse excision and homotopy invariance with Q_0(X) = QCA(X).
- Conceptual proof of Ji-Yang conjecture: derives Q(X (x) Z) ~= Omega Q(X) directly from coarse Mayer-Vietoris.
- Higher-dimensional GNVW index: establishes canonical isomorphisms QCA(Z^n) ~= K_0(Az(Z^{n-1})) generalizing n=1 GNVW.
