# Sweep #14356 — Liu-Rosenberg-Trevino (arXiv:2409.18789): Cup Products, Chern Characters & Equivariant Gap Labeling (`arXiv:2409.18789`, Cycle #1244)

- **Date:** 2026-12-06
- **Paper:** *New results on tilings via cup products and Chern characters on tiling spaces*, `arXiv:2409.18789` (`math.KT`)
- **Contribution:** [#13413 — `contributions/2026-12-06_liu_rosenberg_trevino_equivariant_gap_labeling/NOTE.md`](../contributions/2026-12-06_liu_rosenberg_trevino_equivariant_gap_labeling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14386` | **Lemma ID:** `LEM-2026-12-06-333316603`
- **Verification:** **CLEAN PASS** — verify_liu_rosenberg_trevino_equivariant_gap_labeling.py PASS 648/648 + LiuRosenbergTrevinoEquivGap.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `5b8d9b17e40c495c69f1161289d729c20abae3d4e8f3094a8921d33acd6e82a3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified all 512 basis multiplication triples in Macdonald's H^*(SP^2(T^2); Z) satisfy graded commutativity, associativity, Betti symmetry [1,2,2,2,1], and chi = 0.
Evaluated exact rational Chern characters ch([L]) for 49 bundles c_1 = a*xi_1*xi_2 + b*eta, confirming integrality iff b is even and recovering the index-2 witness c_1 = eta.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for H^*(SP^2(T^2); Z) multiplication, exact square (2ab + b^2), odd/even parity obstruction, R(C_2) evaluation homomorphism, and S_3 character orthogonality.
