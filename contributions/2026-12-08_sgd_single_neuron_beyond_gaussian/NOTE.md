# When Does SGD Learn a Single Neuron beyond Gaussian Inputs? (`arXiv:2612.11027`)

- **Cycle:** `#1936` | **Contrib:** `#18447` | **Sweep:** `#19943`
- **Opportunity ID:** `OPP-2026-12-08-19973`
- **Domain:** `Statistical Learning Theory & Non-Gaussian SGD (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_sgd_single_neuron_beyond_gaussian.py`](./verify_sgd_single_neuron_beyond_gaussian.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=2924d563dc9ce622b24ea09468ccdb1f75615a00f9362b09e19e3231890f49da`
- **Lean 4.36.0 Module:** [`lean/SgdSingleNeuronBeyondGaussian.lean`](./lean/SgdSingleNeuronBeyondGaussian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves projected SGD convergence for non-Gaussian product inputs via componentwise Stein cumulant cancellation, Lindeberg delocalization, and B-spread/l4-incoherence bounds.

- Verified 32 exact-Q checks for B-spread incoherence d*||w||_4^4 <= B_w^2 ||w||_2^2, symmetric cumulant vanishing, and msigma activation positivity
- Formalized 20 Init-only Lean 4.36.0 theorems proving l4_le_linf_sq_mul_l2, cauchy_schwarz_two_coord_sq, and symmetric_third_cumulant_cancel (ALL_ZERO_BAD)
