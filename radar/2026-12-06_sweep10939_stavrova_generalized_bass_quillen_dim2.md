# Sweep #10939 — Generalized Bass-Quillen Conjecture in Krull Dimension <= 2 for Split-Derived Reductive Groups (`arXiv:2512.18868`, Cycle #942)

- **Date:** 2026-12-06
- **Paper:** *On the generalized Bass--Quillen conjecture in dimension 2*, `arXiv:2512.18868` (`Algebraic K-Theory, Reductive Group Schemes & Torsors`)
- **Contribution:** [#10390 — `contributions/2026-12-06_stavrova_generalized_bass_quillen_dim2/NOTE.md`](../contributions/2026-12-06_stavrova_generalized_bass_quillen_dim2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10969` | **Lemma ID:** `LEM-2026-12-06-333316301`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_stavrova_generalized_bass_quillen_dim2.py`, `-W error`, 49 exact Chevalley-Demazure SL_2/SL_3(Z[x,y]) polynomial cocycle, Steinberg commutator, and specialization retraction checks, sha256 `df779cc194ad3244c93500c44aaaf0d9caa848252c5593d921eb10004a87b310`) + Lean 4.36.0 (`StavrovaGeneralizedBassQuillenDim2.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `df779cc194ad3244c93500c44aaaf0d9caa848252c5593d921eb10004a87b310`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Dimension-2 Generalized Bass-Quillen (Theorem thm:main): generalizes Murthy-Suslin-Quillen and Parimala to split-derived reductive group schemes without equicharacteristic assumptions.
- Multiplicative Kernel Transfer (Lemma lem:TG'GT): controls etale vs Zariski H^1 extension kernels along multiplicative-type extensions 1 -> G' -> G -> T -> 1.
