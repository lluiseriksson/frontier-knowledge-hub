# PLAIDEval: A Prompt-Level Axis-controlled Instruction Dataset for Instruction Following with Uniform Evaluation Verifiers: Constructive Lean 4 Universal Controlled-Axis Grid Expansion proving adding a third control axis of `2 <= a3` levels over an `(a1 * a2)` base grid (`1 <= a1, a2`) strictly multiplies prompt coverage `a1 * a2 < (a1 * a2) * a3`

- **Original Paper:** Sara Rosenthal, Siva Sankalp Patel, Kshitij Fadnis, Sadhana Kumaravel, Danish Contractor, [arXiv:2612.06258](https://arxiv.org/abs/2612.06258)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd5684da86044435`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_plaideval_ver.py`](src/verify_plaideval_ver.py), [`lean/PlaidevalVer.lean`](lean/PlaidevalVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sara Rosenthal, Siva Sankalp Patel, Kshitij Fadnis, Sadhana Kumaravel, Danish Contractor ([arXiv:2612.06258](https://arxiv.org/abs/2612.06258), *PLAIDEval: A Prompt-Level Axis-controlled Instruction Dataset for Instruction Following with Uniform Evaluation Verifiers*) study PLAIDEval: A Prompt-Level Axis-controlled Instruction Dataset for Instruction Following with Uniform Evaluation Verifiers.

## Our Verified Contribution

1. **Universal Controlled-Axis Grid Expansion proving adding a third control axis of `2 <= a3` levels over an `(a1 * a2)` base grid (`1 <= a1, a2`) strictly multiplies prompt coverage `a1 * a2 < (a1 * a2) * a3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PLAIDEval Multi-Axis Instruction-Following Cartesian Grid Scaling) (Python `0/0/0`, `dd5684da86044435`):** exact-Q/integer verification.
