# Sweep #19943 — When Does SGD Learn a Single Neuron beyond Gaussian Inputs? (`arXiv:2612.11027`, Cycle #1936)

- **Date:** 2026-12-08
- **Paper:** *When Does SGD Learn a Single Neuron beyond Gaussian Inputs?*, `arXiv:2612.11027` (`Statistical Learning Theory & Non-Gaussian SGD (stat.ML)`)
- **Contribution:** [#18447 — `contributions/2026-12-08_sgd_single_neuron_beyond_gaussian/NOTE.md`](../contributions/2026-12-08_sgd_single_neuron_beyond_gaussian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19973` | **Verifier SHA-256:** `2924d563dc9ce622b24ea09468ccdb1f75615a00f9362b09e19e3231890f49da`
- **Verification:** **CLEAN PASS** — `python -W error verify_sgd_single_neuron_beyond_gaussian.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SgdSingleNeuronBeyondGaussian.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 32 exact-Q checks for B-spread incoherence d*||w||_4^4 <= B_w^2 ||w||_2^2, symmetric cumulant vanishing, and msigma activation positivity
- Formalized 20 Init-only Lean 4.36.0 theorems proving l4_le_linf_sq_mul_l2, cauchy_schwarz_two_coord_sq, and symmetric_third_cumulant_cancel (ALL_ZERO_BAD)
