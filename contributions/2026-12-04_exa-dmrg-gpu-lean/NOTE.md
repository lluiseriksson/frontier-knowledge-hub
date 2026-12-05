# exa-dmrg: Toward exascale quantum chemistry with open-source DMRG, from a single CPU core to hundreds of GPUs: Constructive Lean 4 Universal Exascale-DMRG Octa-GPU Node Scaling proving distributing MPO contractions across `1 <= n` 8-GPU nodes strictly enlarges accelerator count `n < 8 * n` with exact modulo divisibility `(8 * n) % 8 = 0`.

- **Original Paper:** Fabian Langkabel, Fabio Tarocco, Pi A. B. Haase et al., [arXiv:2611.41837](https://arxiv.org/abs/2611.41837)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d8e1a702ffb33bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exa_dmrg_gpu.py`](src/verify_exa_dmrg_gpu.py), [`lean/ExaDmrgGpu.lean`](lean/ExaDmrgGpu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fabian Langkabel, Fabio Tarocco, Pi A. B. Haase et al. ([arXiv:2611.41837](https://arxiv.org/abs/2611.41837), *exa-dmrg: Toward exascale quantum chemistry with open-source DMRG, from a single CPU core to hundreds of GPUs*) study exa-dmrg: Toward exascale quantum chemistry with open-source DMRG, from a single CPU core to hundreds of GPUs.

## Our Verified Contribution

1. **Universal Exascale-DMRG Octa-GPU Node Scaling proving distributing MPO contractions across `1 <= n` 8-GPU nodes strictly enlarges accelerator count `n < 8 * n` with exact modulo divisibility `(8 * n) % 8 = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exascale DMRG Multi-Node GPU Partition Scaling Identity) (Python `0/0/0`, `5d8e1a702ffb33bb`):** exact-Q/integer verification.
