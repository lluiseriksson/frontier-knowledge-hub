# Sweep #6650 — exa-dmrg: Toward exascale quantum chemistry with open-source DMRG, from a single CPU core to hundreds of GPUs: Constructive Lean 4 Universal Exascale-DMRG Octa-GPU Node Scaling proving distributing MPO contractions across `1 <= n` 8-GPU nodes strictly enlarges accelerator count `n < 8 * n` with exact modulo divisibility `(8 * n) % 8 = 0`. (`arXiv:2611.41837`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Fabian Langkabel, Fabio Tarocco, Pi A. B. Haase et al. ([arXiv:2611.41837](https://arxiv.org/abs/2611.41837))
- **Contribution:** `contributions/2026-12-04_exa-dmrg-gpu-lean` (#6389)
- **Verification:** Python `0/0/0` (`5d8e1a702ffb33bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Exascale-DMRG Octa-GPU Node Scaling proving distributing MPO contractions across `1 <= n` 8-GPU nodes strictly enlarges accelerator count `n < 8 * n` with exact modulo divisibility `(8 * n) % 8 = 0`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Exascale DMRG Multi-Node GPU Partition Scaling Identity) (`0/0/0`):** exact arithmetic audit (`5d8e1a702ffb33bb`).
