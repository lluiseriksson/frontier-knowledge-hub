# QUADS: An SDP-Based Branch-and-Bound Solver for the Quadratic Assignment Problem: Constructive Lean 4 Optimal-Control Primal-Dual Duality Split

- **Original Paper:** Di Hou, Thai P.D. Nguyen, Kim-Chuan Toh, [arXiv:2611.37131](https://arxiv.org/abs/2611.37131)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd8679cf6cc8cdcb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quads_sdp_based_branch_37131.py`](src/verify_quads_sdp_based_branch_37131.py), [`lean/QuadsSdpBasedBranch37131.lean`](lean/QuadsSdpBasedBranch37131.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Di Hou, Thai P.D. Nguyen, Kim-Chuan Toh ([arXiv:2611.37131](https://arxiv.org/abs/2611.37131), *QUADS: An SDP-Based Branch-and-Bound Solver for the Quadratic Assignment Problem*) present results in math.OC.

## Our Verified Contribution

1. **Universal Optimal-Control Primal-Dual Duality Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `dd8679cf6cc8cdcb`):** exact rational/integer verification.
