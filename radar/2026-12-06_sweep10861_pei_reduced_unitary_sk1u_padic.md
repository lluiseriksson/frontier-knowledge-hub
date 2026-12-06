# Sweep #10861 — Triviality of SK1U(A, tau) & Unitary Kneser-Tits Over Function Fields of p-adic Curves (p != 2) (`arXiv:2604.06617`, Cycle #864)

- **Date:** 2026-12-06
- **Paper:** *Reduced Unitary Whitehead Groups over Function Fields of p-adic Curves*, `arXiv:2604.06617` (`Reduced Unitary Whitehead Groups, Involutions & p-adic Curve Function Fields`)
- **Contribution:** [#10312 — `contributions/2026-12-06_pei_reduced_unitary_sk1u_padic/NOTE.md`](../contributions/2026-12-06_pei_reduced_unitary_sk1u_padic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10891` | **Lemma ID:** `LEM-2026-12-06-333316223`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_pei_reduced_unitary_sk1u_padic.py`, `-W error`, 288 exact quaternion/unitary norm-closure and symmetric-unit decomposition checks, sha256 `57d0397806880f33c28aad57e4f8d85b478ad87e2df80a6968e042970ae80273`) + Lean 4.36.0 (`PeiReducedUnitarySk1uPadic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `57d0397806880f33c28aad57e4f8d85b478ad87e2df80a6968e042970ae80273`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Reduced unitary Whitehead vanishing (Theorem thm9.2): proves SK1U(A, tau) = 1 for exponent-2 central simple algebras over function fields of p-adic curves (p != 2).
- Harbater-Hartmann-Krashen patching (Sections 2-9): combines discrete-valuation generic points, 2-dimensional complete nodal fields, and three-field global patching.
- Unitary Kneser-Tits & R-equivalence (Theorem thm9.1): yields SU(Phi)/TU(Phi) ~= Wh(SU(Phi), F_0) ~= SU(Phi)(F_0)/R(SU(Phi))(F_0) = 1.
