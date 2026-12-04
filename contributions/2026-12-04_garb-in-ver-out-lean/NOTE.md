# Garbage In, Verified Out When the Verifier Is Wrong: Constructive Lean 4 Universal Faulty-Verifier Precision Loss proving that any positive false-acceptance count `nFp >= 1` inside verifier-approved outputs (`nTp + nFp = nAcc`) strictly degrades certified precision below 100% (`nTp < nAcc ∧ nAcc - nTp = nFp`)

- **Original Paper:** Kervin Joshua Lucas, Inhi Kim, [arXiv:2612.05155](https://arxiv.org/abs/2612.05155)
- **Date (UTC):** 2026-12-04T19:00:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4f32f59b6ff34b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_garb_in_ver_out.py`](src/verify_garb_in_ver_out.py), [`lean/GarbInVerOut.lean`](lean/GarbInVerOut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kervin Joshua Lucas, Inhi Kim ([arXiv:2612.05155](https://arxiv.org/abs/2612.05155), *Garbage In, Verified Out When the Verifier Is Wrong*) study Garbage In, Verified Out When the Verifier Is Wrong.

## Our Verified Contribution

1. **Universal Faulty-Verifier Precision Loss proving that any positive false-acceptance count `nFp >= 1` inside verifier-approved outputs (`nTp + nFp = nAcc`) strictly degrades certified precision below 100% (`nTp < nAcc ∧ nAcc - nTp = nFp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Garbage In, Verified Out Faulty-Verifier False-Acceptance Pollution Bound) (Python `0/0/0`, `e4f32f59b6ff34b0`):** exact-Q/integer verification.
