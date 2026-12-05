# Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe$_2$/MoTe$_2$ Bilayers: Constructive Lean 4 Universal Bulk-Edge Current Partition proving total spin-current weight `jTot` split into closed bulk spin-loop currents `jBulk` and topological boundary edge currents `1 <= jEdge` (`jBulk + jEdge = jTot`) satisfies `jBulk < jTot` and `jTot - jBulk = jEdge`.

- **Original Paper:** Po-Jui Chen, Kevin P. Lucht, Andreas Gleis et al., [arXiv:2611.34880](https://arxiv.org/abs/2611.34880)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b357d8abb3817f39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wse2_mote2_slc.py`](src/verify_wse2_mote2_slc.py), [`lean/Wse2Mote2Slc.lean`](lean/Wse2Mote2Slc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Po-Jui Chen, Kevin P. Lucht, Andreas Gleis et al. ([arXiv:2611.34880](https://arxiv.org/abs/2611.34880), *Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe$_2$/MoTe$_2$ Bilayers*) study Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe$_2$/MoTe$_2$ Bilayers.

## Our Verified Contribution

1. **Universal Bulk-Edge Current Partition proving total spin-current weight `jTot` split into closed bulk spin-loop currents `jBulk` and topological boundary edge currents `1 <= jEdge` (`jBulk + jEdge = jTot`) satisfies `jBulk < jTot` and `jTot - jBulk = jEdge`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WSe2/MoTe2 Correlated Topological-State Bulk-Loop vs Chiral-Edge Current Split) (Python `0/0/0`, `b357d8abb3817f39`):** exact-Q/integer verification.
