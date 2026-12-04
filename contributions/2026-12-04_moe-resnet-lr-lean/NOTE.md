# On the role of Learning Rate in a Mixture-of-Experts ResNets: Constructive Lean 4 Universal 3-Expert Load-Balance Sandwich proving routing `N = c1 + c2 + c3` tokens across 3 experts guarantees `3 * min c1 (min c2 c3) <= N <= 3 * max c1 (max c2 c3)`

- **Original Paper:** Mateusz Pyla, Stanisław Jastrzębski, Igor Podolak, [arXiv:2612.05919](https://arxiv.org/abs/2612.05919)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37d26275923e8bc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moe_resnet_lr.py`](src/verify_moe_resnet_lr.py), [`lean/MoeResnetLr.lean`](lean/MoeResnetLr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mateusz Pyla, Stanisław Jastrzębski, Igor Podolak ([arXiv:2612.05919](https://arxiv.org/abs/2612.05919), *On the role of Learning Rate in a Mixture-of-Experts ResNets*) study On the role of Learning Rate in a Mixture-of-Experts ResNets.

## Our Verified Contribution

1. **Universal 3-Expert Load-Balance Sandwich proving routing `N = c1 + c2 + c3` tokens across 3 experts guarantees `3 * min c1 (min c2 c3) <= N <= 3 * max c1 (max c2 c3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MoE-ResNet Expert Routing Load-Balance Pigeonhole Envelope) (Python `0/0/0`, `37d26275923e8bc4`):** exact-Q/integer verification.
