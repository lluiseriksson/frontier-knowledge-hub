# Answer or Abstain? Point-Token Evidence for Frozen 3D-LLMs: Constructive Lean 4 Universal Selective-Abstention Coverage Bound proving positive abstention count `nAbstain >= 1` with `nAnswer + nAbstain = nQuery` guarantees `nAnswer < nQuery`

- **Original Paper:** Michael Elgin, Shivanand Venkanna Sheshappanavar, [arXiv:2612.00479](https://arxiv.org/abs/2612.00479)
- **Date (UTC):** 2026-12-04T12:06:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cffc538a6bd0f5a6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pointtok_abstain_ev.py`](src/verify_pointtok_abstain_ev.py), [`lean/PointtokAbstainEv.lean`](lean/PointtokAbstainEv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Elgin, Shivanand Venkanna Sheshappanavar ([arXiv:2612.00479](https://arxiv.org/abs/2612.00479), *Answer or Abstain? Point-Token Evidence for Frozen 3D-LLMs*) study Answer or Abstain? Point-Token Evidence for Frozen 3D-LLMs.

## Our Verified Contribution

1. **Universal Selective-Abstention Coverage Bound proving positive abstention count `nAbstain >= 1` with `nAnswer + nAbstain = nQuery` guarantees `nAnswer < nQuery` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Point-Token Evidence Abstention Partition for Frozen 3D-LLMs) (Python `0/0/0`, `cffc538a6bd0f5a6`):** exact-Q/integer verification.
