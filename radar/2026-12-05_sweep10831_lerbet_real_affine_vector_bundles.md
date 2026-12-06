# Sweep #10831 — Resolution of Kucharz Questions (A) & (B) on Smooth Real Affine Threefolds (`arXiv:2605.22706`, Cycle #834)

- **Date:** 2026-12-05
- **Paper:** *On the cohomological classification of vector bundles on smooth real affine surfaces and threefolds*, `arXiv:2605.22706` (`Real Affine Threefolds, Vector Bundle Classification & Motivic Obstructions`)
- **Contribution:** [#10282 — `contributions/2026-12-05_lerbet_real_affine_vector_bundles/NOTE.md`](../contributions/2026-12-05_lerbet_real_affine_vector_bundles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10861` | **Lemma ID:** `LEM-2026-12-05-333316193`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lerbet_real_affine_vector_bundles.py`, `-W error`, 33 exact F2-Steenrod/Kucharz-obstruction/Whitney-splitting checks, sha256 `fa4051098a2ca400ef61e2fce53d5b13c9bdba3658933c372ca926da94855cae`) + Lean 4.36.0 (`LerbetRealAffineVectorBundles.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fa4051098a2ca400ef61e2fce53d5b13c9bdba3658933c372ca926da94855cae`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Kucharz Question (B) solved affirmatively (Theorem theo:question_B_kucharz): proves Sq(w_2) + w_1 u w_2 = 0 completely characterizes rank-2 Chern pairs on smooth real affine threefolds.
- Counterexample to Question (A) (Proposition prop:ce_qu_A): exhibits the first non-stably-free projective module over a 3D smooth affine R-algebra with c_1=c_2=0.
- Optimal real-locus injectivity (Theorem theo:classification_by_chern_classes): removes Kucharz's C-rationality assumption when X(R) has no compact connected component.
