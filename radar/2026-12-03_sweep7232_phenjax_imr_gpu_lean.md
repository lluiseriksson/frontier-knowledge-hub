# Sweep #7232 — phenjax: the IMRPhenomT waveform family in JAX for accelerated analyses on CPUs and GPUs: Constructive Lean 4 Universal GPU Waveform Speedup proving JAX-compiled IMRPhenomT evaluation time `1 <= tJax` strictly below baseline CPU time `tCpu` (`tJax < tCpu`) saves `tCpu - tJax` latency with `1 ≤ tCpu - tJax`, `tCpu - tJax < tCpu`, and `(tCpu - tJax) + tJax = tCpu`. (`arXiv:2611.34747`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Andrea Begnoni ([arXiv:2611.34747](https://arxiv.org/abs/2611.34747))
- **Contribution:** `contributions/2026-12-04_phenjax-imr-gpu-lean` (#6970)
- **Verification:** Python `0/0/0` (`9695324feabe8edd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GPU Waveform Speedup proving JAX-compiled IMRPhenomT evaluation time `1 <= tJax` strictly below baseline CPU time `tCpu` (`tJax < tCpu`) saves `tCpu - tJax` latency with `1 ≤ tCpu - tJax`, `tCpu - tJax < tCpu`, and `(tCpu - tJax) + tJax = tCpu`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (phenjax JAX-Accelerated IMRPhenomT Waveform-Evaluation Speedup Bound) (`0/0/0`):** exact arithmetic audit (`9695324feabe8edd`).
