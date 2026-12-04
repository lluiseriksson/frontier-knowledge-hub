# SafeRoute-MoE: Safety-Criticality-Aware Deterministic Routing for Real-Time Driving Vision-Language-Action Models: Constructive Lean 4 Universal real-time braking-deadline conservation proving whenever deterministic routing plus expert execution meets physical braking deadline (`tRoute + tExec <= tBrake`), total latency plus residual safety slack recovers exact `tBrake`

- **Original Paper:** Zikun Guo, Chongchong Song, Minglan Chen, Jinyou Zhai, Rongjin Zou, [arXiv:2612.03080](https://arxiv.org/abs/2612.03080)
- **Date (UTC):** 2026-12-04T04:51:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e22c7b1e5e31c57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_saferoute_moe.py`](src/verify_saferoute_moe.py), [`lean/SaferouteMoe.lean`](lean/SaferouteMoe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zikun Guo, Chongchong Song, Minglan Chen, Jinyou Zhai, Rongjin Zou ([arXiv:2612.03080](https://arxiv.org/abs/2612.03080), *SafeRoute-MoE: Safety-Criticality-Aware Deterministic Routing for Real-Time Driving Vision-Language-Action Models*) study SafeRoute-MoE: Safety-Criticality-Aware Deterministic Routing for Real-Time Driving Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal real-time braking-deadline conservation proving whenever deterministic routing plus expert execution meets physical braking deadline (`tRoute + tExec <= tBrake`), total latency plus residual safety slack recovers exact `tBrake` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SafeRoute-MoE Deterministic Hazard-Braking Deadline Slack Conservation) (Python `0/0/0`, `0e22c7b1e5e31c57`):** exact-Q/integer verification.
