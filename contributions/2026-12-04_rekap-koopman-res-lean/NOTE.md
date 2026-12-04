# ReKAP: Residual Koopman Adaptation of Pretrained World Models: Constructive Lean 4 Universal residual-Koopman superposition proving evolving a lifted world state `x` under pretrained operator `k0` plus residual adaptation `dk` splits identically into `(k0 + dk) * x = k0 * x + dk * x`

- **Original Paper:** Yinhong Qin, Sriram S. K. S. Narayanan, Umesh Vaidya, Luyang Zhao, [arXiv:2612.00711](https://arxiv.org/abs/2612.00711)
- **Date (UTC):** 2026-12-04T12:05:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a2c132a48bc3850`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rekap_koopman_res.py`](src/verify_rekap_koopman_res.py), [`lean/RekapKoopmanRes.lean`](lean/RekapKoopmanRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yinhong Qin, Sriram S. K. S. Narayanan, Umesh Vaidya, Luyang Zhao ([arXiv:2612.00711](https://arxiv.org/abs/2612.00711), *ReKAP: Residual Koopman Adaptation of Pretrained World Models*) study ReKAP: Residual Koopman Adaptation of Pretrained World Models.

## Our Verified Contribution

1. **Universal residual-Koopman superposition proving evolving a lifted world state `x` under pretrained operator `k0` plus residual adaptation `dk` splits identically into `(k0 + dk) * x = k0 * x + dk * x` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReKAP Residual Koopman Operator Additive Superposition) (Python `0/0/0`, `4a2c132a48bc3850`):** exact-Q/integer verification.
