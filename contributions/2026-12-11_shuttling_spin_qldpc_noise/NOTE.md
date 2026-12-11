# High-rate Quantum LDPC codes on a near-term shuttling spin-qubit processor under correlated noise (`arXiv:2612.17296`)

- **Cycle:** `#3488` | **Contrib:** `#27243` | **Sweep:** `#30394`
- **Opportunity ID:** `OPP-2026-12-11-30299`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_shuttling_spin_qldpc_noise.py`](./verify_shuttling_spin_qldpc_noise.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a91da10f1debc2d1e7d92928145d8f54a769dce72eea1d5976445599714e27c7`
- **Lean 4.36.0 Module:** [`ShuttlingSpinQldpcNoise.lean`](./ShuttlingSpinQldpcNoise.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact single-qubit Pauli twirl unit normalization q_I + sum q_a = 1 (eq:single-qubit-twirl) on (3,4,12)/13 & (5,12,13) Pythagorean triples, 54-dot shuttling layout 2x27/3x18 & 1/7 < 1/6 < 1/4 qLDPC rates, and 4x CPMG cubic variance drop (eq:cpmgvar).

- Verified 3 exact-Q shuttling-qLDPC suites confirming single-qubit twirl normalization, 54-dot encoding rates & Bell pair fit, and CPMG 4x pulse-doubling scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including twirl_normalization_identity, code_rate_ordering_steane_bb_12, and cpmg_pulse_doubling_quarter_var (ALL_ZERO_BAD)
