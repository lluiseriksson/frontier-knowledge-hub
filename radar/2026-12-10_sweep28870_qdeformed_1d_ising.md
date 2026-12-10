# Sweep #28870 — A q-deformed Hamiltonian for the one-dimensional Ising model (`arXiv:2612.08472`, Cycle #3299)

- **Date:** 2026-12-10
- **Paper:** *A q-deformed Hamiltonian for the one-dimensional Ising model*, `arXiv:2612.08472` (`Mathematical Physics (math-ph)`)
- **Contribution:** [#25884 — `contributions/2026-12-10_qdeformed_1d_ising/NOTE.md`](../contributions/2026-12-10_qdeformed_1d_ising/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28775` | **Verifier SHA-256:** `01e8fc88ad76e13c78c33775ca27202229c1ac54443939b90b3b185f7095a56c`
- **Verification:** **CLEAN PASS** — `python -W error verify_qdeformed_1d_ising.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Qdeformed1dIsing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q statistical-mechanics suites confirming periodic Ising local splitting, exact Tsallis oplus_q abelian group homomorphism 9/8, and transfer eigenvalues
- Formalized 20 Init-only Lean 4.36.0 theorems including q_add_homomorphism, q_add_associative, and transfer_matrix_det_pos (ALL_ZERO_BAD)
