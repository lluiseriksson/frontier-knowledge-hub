# Sweep #5584 — On the role of Learning Rate in a Mixture-of-Experts ResNets: Constructive Lean 4 Universal 3-Expert Load-Balance Sandwich proving routing `N = c1 + c2 + c3` tokens across 3 experts guarantees `3 * min c1 (min c2 c3) <= N <= 3 * max c1 (max c2 c3)` (`arXiv:2612.05919`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Mateusz Pyla, Stanisław Jastrzębski, Igor Podolak ([arXiv:2612.05919](https://arxiv.org/abs/2612.05919))
- **Contribution:** `contributions/2026-12-04_moe-resnet-lr-lean` (#5420)
- **Verification:** Python `0/0/0` (`37d26275923e8bc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3-Expert Load-Balance Sandwich proving routing `N = c1 + c2 + c3` tokens across 3 experts guarantees `3 * min c1 (min c2 c3) <= N <= 3 * max c1 (max c2 c3)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MoE-ResNet Expert Routing Load-Balance Pigeonhole Envelope) (`0/0/0`):** exact arithmetic audit (`37d26275923e8bc4`).
