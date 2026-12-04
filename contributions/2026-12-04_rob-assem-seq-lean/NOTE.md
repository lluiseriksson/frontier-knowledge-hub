# An Integrated Framework for Robotic Assembly Sequence Discovery with Gripper-Aware Feasibility and Force-Guided Execution: Constructive Lean 4 Universal Gripper-Feasibility Search Pruning proving positive collision-pruned assembly permutations `nPrun >= 1` under `nFeas + nPrun = nPerm` guarantee `nFeas < nPerm`

- **Original Paper:** Anton Kim, Chang Shu, Aigerim Nurbayeva, Shinkyu Park, [arXiv:2612.04597](https://arxiv.org/abs/2612.04597)
- **Date (UTC):** 2026-12-04T18:58:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7dba84e213a3bb7f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rob_assem_seq.py`](src/verify_rob_assem_seq.py), [`lean/RobAssemSeq.lean`](lean/RobAssemSeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anton Kim, Chang Shu, Aigerim Nurbayeva, Shinkyu Park ([arXiv:2612.04597](https://arxiv.org/abs/2612.04597), *An Integrated Framework for Robotic Assembly Sequence Discovery with Gripper-Aware Feasibility and Force-Guided Execution*) study An Integrated Framework for Robotic Assembly Sequence Discovery with Gripper-Aware Feasibility and Force-Guided Execution.

## Our Verified Contribution

1. **Universal Gripper-Feasibility Search Pruning proving positive collision-pruned assembly permutations `nPrun >= 1` under `nFeas + nPrun = nPerm` guarantee `nFeas < nPerm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robotic Assembly Gripper-Aware Feasibility Pruning Bound) (Python `0/0/0`, `7dba84e213a3bb7f`):** exact-Q/integer verification.
