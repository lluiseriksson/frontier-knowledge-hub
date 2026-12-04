# One Encoder, Many Nuances: Adding On-Device Text Classification Tasks in Closed Form: Constructive Lean 4 Universal Shared-Encoder Parameter Dominance proving sharing one encoder `e >= 1` across `k >= 2` closed-form heads `h` strictly beats `k` separate encoders (`e + k * h < k * (e + h)`)

- **Original Paper:** Sayan Rakshit, [arXiv:2612.00445](https://arxiv.org/abs/2612.00445)
- **Date (UTC):** 2026-12-04T12:06:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72edceb2e7db71ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_closedform_txt_enc.py`](src/verify_closedform_txt_enc.py), [`lean/ClosedformTxtEnc.lean`](lean/ClosedformTxtEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sayan Rakshit ([arXiv:2612.00445](https://arxiv.org/abs/2612.00445), *One Encoder, Many Nuances: Adding On-Device Text Classification Tasks in Closed Form*) study One Encoder, Many Nuances: Adding On-Device Text Classification Tasks in Closed Form.

## Our Verified Contribution

1. **Universal Shared-Encoder Parameter Dominance proving sharing one encoder `e >= 1` across `k >= 2` closed-form heads `h` strictly beats `k` separate encoders (`e + k * h < k * (e + h)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Closed-Form Shared-Encoder Multi-Task Parameter Savings) (Python `0/0/0`, `72edceb2e7db71ed`):** exact-Q/integer verification.
