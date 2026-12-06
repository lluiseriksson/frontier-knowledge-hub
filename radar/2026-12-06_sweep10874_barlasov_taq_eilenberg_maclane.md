# Sweep #10874 — Cartan-Style Computation of TAQ_*(HF_p, S), TAQ_*(HZ, S; HF_p) & TAQ_*(HZ/p^n, S; HF_p) (`arXiv:2603.18932`, Cycle #877)

- **Date:** 2026-12-06
- **Paper:** *On Topological Andre-Quillen homology of Eilenberg-MacLane spectra*, `arXiv:2603.18932` (`Topological Andre-Quillen Homology, Higher THH & Eilenberg-MacLane Spectra`)
- **Contribution:** [#10325 — `contributions/2026-12-06_barlasov_taq_eilenberg_maclane/NOTE.md`](../contributions/2026-12-06_barlasov_taq_eilenberg_maclane/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10904` | **Lemma ID:** `LEM-2026-12-06-333316236`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_barlasov_taq_eilenberg_maclane.py`, `-W error`, 45 exact Cartan admissible-sequence/THH^[n] excess/B^n degree checks, sha256 `a8f5433cf8dbde0b56b60f52862ed3b49060b27d07b0b956c0f5afa526f63ae8`) + Lean 4.36.0 (`BarlasovTaqEilenbergMaclane.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a8f5433cf8dbde0b56b60f52862ed3b49060b27d07b0b956c0f5afa526f63ae8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cartan-style TAQ(HF_p, S) & TAQ(HZ, S; HF_p) (Eqs. stabFp, TAQint): derives Basterra-Mandell/Brantner-Mathew bases and computes integral mod-p reduced TAQ via higher THH^[n].
- Torsion quotient & rational vanishing (Eq. taqzpn, Prop. Zrational): splits TAQ_*(HZ/p^n, S; HF_p) via generalized Brun juggling and proves TAQ_*(HZ, S) has zero rational summands.
- Relative HZ base computation (Prop. TAQ(Z/p^n,Z)): evaluates TAQ_*(HZ/p^n, HZ) ~= Sigma^2 A_p/(beta) with degree-1 F_p shift correction via Richter's spectral sequence.
