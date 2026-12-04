# Sweep #5391 — A Formal Verification Approach for Mitigating Neural Network Approximations of ACAS-Xu: Constructive Lean 4 Universal Shielded-Airspace Safety Coverage proving partitioning airspace safety cells `nTot` into directly NN-verified cells `nVer` and formal-fallback shielded cells `nShield` (`nVer + nShield = nTot`) achieves 100% certified coverage with zero unmitigated violations `nTot - (nVer + nShield) = 0` (`arXiv:2612.05530`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Martin Boniol (ISAE-SUPAERO), Julien Brunel, Jean-Baptiste Chaudron (ISAE-SUPAERO), Christophe Garion (ISAE-SUPAERO), Xavier Thirioux (ISAE-SUPAERO) ([arXiv:2612.05530](https://arxiv.org/abs/2612.05530))
- **Contribution:** `contributions/2026-12-04_acasxu-nn-ver-lean` (#5227)
- **Verification:** Python `0/0/0` (`b8cd06ff6f0dc1db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Shielded-Airspace Safety Coverage proving partitioning airspace safety cells `nTot` into directly NN-verified cells `nVer` and formal-fallback shielded cells `nShield` (`nVer + nShield = nTot`) achieves 100% certified coverage with zero unmitigated violations `nTot - (nVer + nShield) = 0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ACAS-Xu Neural-Network Formal-Verification Shielding Coverage Bound) (`0/0/0`):** exact arithmetic audit (`b8cd06ff6f0dc1db`).
