# Sweep #4981 — ArticuLatent: Grounding Articulation in Generative Latent Space: Constructive Lean 4 Universal Joint-Limit Clamping Soundness proving projecting any decoded articulation parameter `q` onto feasible joint range `[qLo, qHi]` (`qLo <= qHi`) via `Int.min qHi (Int.max qLo q)` satisfies `qLo <= proj ∧ proj <= qHi` (`arXiv:2612.04937`)

- **Date (UTC):** 2026-12-04T18:59:43Z
- **Original author(s):** Jiayi Liu, Bowen Wen, Zixi Liu, Yan Chang, Soha Pouya, Stan Birchfield, Tianwei Shen, Hesam Rabeti ([arXiv:2612.04937](https://arxiv.org/abs/2612.04937))
- **Contribution:** `contributions/2026-12-04_articulatent-gen-lean` (#4835)
- **Verification:** Python `0/0/0` (`0ee7fde1255f0b43`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Joint-Limit Clamping Soundness proving projecting any decoded articulation parameter `q` onto feasible joint range `[qLo, qHi]` (`qLo <= qHi`) via `Int.min qHi (Int.max qLo q)` satisfies `qLo <= proj ∧ proj <= qHi` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ArticuLatent Articulated-Joint Feasibility Interval Clamping Bound) (`0/0/0`):** exact arithmetic audit (`0ee7fde1255f0b43`).
