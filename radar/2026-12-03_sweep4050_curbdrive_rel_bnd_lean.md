# Sweep #4050 — CurbDrive: Curbing Residual Perturbation via Late-Stage Bounded Reliability Fusion for Safe End-to-End Driving: Constructive Lean 4 Universal bounded-residual steering safety proving clamping late-stage residual correction `r` within `[-cap, cap]` (`-cap <= r` and `r <= cap`) guarantees fused control `u + r` stays inside `[u - cap, u + cap]` (`arXiv:2612.01597`)

- **Date (UTC):** 2026-12-04T09:45:03Z
- **Original author(s):** Linxuan Fang, Tengyuan Liu, Zhiqiang Yan, Changyin Sun, Yao Yu ([arXiv:2612.01597](https://arxiv.org/abs/2612.01597))
- **Contribution:** `contributions/2026-12-04_curbdrive-rel-bnd-lean` (#3950)
- **Verification:** Python `0/0/0` (`bdff4780796f9c9f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal bounded-residual steering safety proving clamping late-stage residual correction `r` within `[-cap, cap]` (`-cap <= r` and `r <= cap`) guarantees fused control `u + r` stays inside `[u - cap, u + cap]` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CurbDrive Bounded Residual-Perturbation Safety Envelope) (`0/0/0`):** exact arithmetic audit (`bdff4780796f9c9f`).
