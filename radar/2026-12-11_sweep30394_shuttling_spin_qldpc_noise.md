# Sweep #30394 — High-rate Quantum LDPC codes on a near-term shuttling spin-qubit processor under correlated noise (`arXiv:2612.17296`, Cycle #3488)

- **Date:** 2026-12-11
- **Paper:** *High-rate Quantum LDPC codes on a near-term shuttling spin-qubit processor under correlated noise*, `arXiv:2612.17296` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27243 — `contributions/2026-12-11_shuttling_spin_qldpc_noise/NOTE.md`](../contributions/2026-12-11_shuttling_spin_qldpc_noise/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30299` | **Verifier SHA-256:** `a91da10f1debc2d1e7d92928145d8f54a769dce72eea1d5976445599714e27c7`
- **Verification:** **CLEAN PASS** — `python -W error verify_shuttling_spin_qldpc_noise.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShuttlingSpinQldpcNoise.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q shuttling-qLDPC suites confirming single-qubit twirl normalization, 54-dot encoding rates & Bell pair fit, and CPMG 4x pulse-doubling scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including twirl_normalization_identity, code_rate_ordering_steane_bb_12, and cpmg_pulse_doubling_quarter_var (ALL_ZERO_BAD)
