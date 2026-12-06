# Sweep #10839 — Non-R-Trivial Proper Projective Similitudes PSim^+(A,sigma)/R != 1 for Degree-6 Involutions (`arXiv:2605.09110`, Cycle #842)

- **Date:** 2026-12-05
- **Paper:** *Non-R-trivial proper projective similitudes in type A_3 = D_3*, `arXiv:2605.09110` (`Linear Algebraic Groups, Orthogonal Involutions & R-Equivalence in Type A_3 = D_3`)
- **Contribution:** [#10290 — `contributions/2026-12-05_archita_becher_non_r_trivial_a3_d3/NOTE.md`](../contributions/2026-12-05_archita_becher_non_r_trivial_a3_d3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10869` | **Lemma ID:** `LEM-2026-12-05-333316201`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_archita_becher_non_r_trivial_a3_d3.py`, `-W error`, 494 exact Hilbert-symbol/norm-subgroup/Pfister checks, sha256 `84686c5336e470910f7d3a34c68553ed9127614439a56374e075e2e2e6e04fd6`) + Lean 4.36.0 (`ArchitaBecherNonRTrivialA3D3.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `84686c5336e470910f7d3a34c68553ed9127614439a56374e075e2e2e6e04fd6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Merkurjev quotient formula (Theorem T:MerkProp9): PSim^+(A,sigma)(K)/R ~= (N_{L/K}^* cap (Nrd_{Q1}^* Nrd_{Q2}^*))/(N_{L/K}^* cap Nrd_{Qk}^*) in type D_3.
- Pfister existence criterion (Proposition D3-ex-construction): an anisotropic torsion 3-fold Pfister form over K yields PSim^+(A,sigma)(K)/R != 1.
- Arithmetic & geometric scope: applies to finitely generated transcendental extensions of local/global number fields and tr.deg >= 3 extensions of R.
