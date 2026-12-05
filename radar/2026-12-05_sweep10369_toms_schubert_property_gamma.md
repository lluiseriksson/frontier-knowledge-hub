# Sweep #10369 — Schubert Calculus Obstruction to Uniform Property Gamma at Quadratic Growth Threshold (`arXiv:2606.12188`, Cycle #817)

- **Date:** 2026-12-05
- **Paper:** *Schubert Calculus and Uniform Property Gamma*, `arXiv:2606.12188` (`Operator Algebras, Classification, Uniform Property Gamma & Schubert Calculus`)
- **Contribution:** [#9907 — `contributions/2026-12-05_toms_schubert_property_gamma/NOTE.md`](../contributions/2026-12-05_toms_schubert_property_gamma/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10399` | **Lemma ID:** `LEM-2026-12-05-333316176`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_toms_schubert_property_gamma.py`, `-W error`, 128 exact Grassmannian/Thom-Porteous/growth checks, sha256 `50c1eda35d1afc96c0f5f6457b8b1d09c736d748ad70c0238f8fd7aee9184668`) + Lean 4.36.0 (`TomsSchubertPropertyGamma.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `50c1eda35d1afc96c0f5f6457b8b1d09c736d748ad70c0238f8fd7aee9184668`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Negative solution to STW Problem XIX (Theorem simplenogamma): builds a unital simple separable nuclear non-elementary AH algebra without uniform property Gamma.
- Sharp quadratic threshold: combines Thom-Porteous equal-rank degeneracy codimension (Delta r)^2 with Kessinger-Toms to lock quadratic dimension growth dim(X_i)/rank(q_i)^2 as the exact threshold.
- Tracial vs Murray-von-Neumann separation: trace-agreeing projections stay inequivalent in the uniform tracial completion along the inductive system.
