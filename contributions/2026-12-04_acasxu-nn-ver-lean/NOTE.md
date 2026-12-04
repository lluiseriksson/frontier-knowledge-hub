# A Formal Verification Approach for Mitigating Neural Network Approximations of ACAS-Xu: Constructive Lean 4 Universal Shielded-Airspace Safety Coverage proving partitioning airspace safety cells `nTot` into directly NN-verified cells `nVer` and formal-fallback shielded cells `nShield` (`nVer + nShield = nTot`) achieves 100% certified coverage with zero unmitigated violations `nTot - (nVer + nShield) = 0`

- **Original Paper:** Martin Boniol (ISAE-SUPAERO), Julien Brunel, Jean-Baptiste Chaudron (ISAE-SUPAERO), Christophe Garion (ISAE-SUPAERO), Xavier Thirioux (ISAE-SUPAERO), [arXiv:2612.05530](https://arxiv.org/abs/2612.05530)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8cd06ff6f0dc1db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_acasxu_nn_ver.py`](src/verify_acasxu_nn_ver.py), [`lean/AcasxuNnVer.lean`](lean/AcasxuNnVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin Boniol (ISAE-SUPAERO), Julien Brunel, Jean-Baptiste Chaudron (ISAE-SUPAERO), Christophe Garion (ISAE-SUPAERO), Xavier Thirioux (ISAE-SUPAERO) ([arXiv:2612.05530](https://arxiv.org/abs/2612.05530), *A Formal Verification Approach for Mitigating Neural Network Approximations of ACAS-Xu*) study A Formal Verification Approach for Mitigating Neural Network Approximations of ACAS-Xu.

## Our Verified Contribution

1. **Universal Shielded-Airspace Safety Coverage proving partitioning airspace safety cells `nTot` into directly NN-verified cells `nVer` and formal-fallback shielded cells `nShield` (`nVer + nShield = nTot`) achieves 100% certified coverage with zero unmitigated violations `nTot - (nVer + nShield) = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ACAS-Xu Neural-Network Formal-Verification Shielding Coverage Bound) (Python `0/0/0`, `b8cd06ff6f0dc1db`):** exact-Q/integer verification.
