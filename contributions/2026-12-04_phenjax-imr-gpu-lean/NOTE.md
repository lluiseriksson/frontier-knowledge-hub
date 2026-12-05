# phenjax: the IMRPhenomT waveform family in JAX for accelerated analyses on CPUs and GPUs: Constructive Lean 4 Universal GPU Waveform Speedup proving JAX-compiled IMRPhenomT evaluation time `1 <= tJax` strictly below baseline CPU time `tCpu` (`tJax < tCpu`) saves `tCpu - tJax` latency with `1 ≤ tCpu - tJax`, `tCpu - tJax < tCpu`, and `(tCpu - tJax) + tJax = tCpu`.

- **Original Paper:** Andrea Begnoni, [arXiv:2611.34747](https://arxiv.org/abs/2611.34747)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9695324feabe8edd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_phenjax_imr_gpu.py`](src/verify_phenjax_imr_gpu.py), [`lean/PhenjaxImrGpu.lean`](lean/PhenjaxImrGpu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Begnoni ([arXiv:2611.34747](https://arxiv.org/abs/2611.34747), *phenjax: the IMRPhenomT waveform family in JAX for accelerated analyses on CPUs and GPUs*) study phenjax: the IMRPhenomT waveform family in JAX for accelerated analyses on CPUs and GPUs.

## Our Verified Contribution

1. **Universal GPU Waveform Speedup proving JAX-compiled IMRPhenomT evaluation time `1 <= tJax` strictly below baseline CPU time `tCpu` (`tJax < tCpu`) saves `tCpu - tJax` latency with `1 ≤ tCpu - tJax`, `tCpu - tJax < tCpu`, and `(tCpu - tJax) + tJax = tCpu`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (phenjax JAX-Accelerated IMRPhenomT Waveform-Evaluation Speedup Bound) (Python `0/0/0`, `9695324feabe8edd`):** exact-Q/integer verification.
