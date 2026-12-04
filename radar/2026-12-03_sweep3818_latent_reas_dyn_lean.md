# Sweep #3818 — Characterizing Latent Reasoning Dynamics in LLMs: Constructive Lean 4 Universal reasoning-step efficiency bound proving fewer latent forward steps than explicit CoT tokens (`tLat < tCoT`) strictly reduces total sequential steps across `1 <= B` queries (`B * tLat < B * tCoT`) (`arXiv:2612.02425`)

- **Date (UTC):** 2026-12-04T09:44:11Z
- **Original author(s):** Prateek Humane, Supriyo Chakraborty, Atharv Naphade, Sabmit Sahu, Irina Rish ([arXiv:2612.02425](https://arxiv.org/abs/2612.02425))
- **Contribution:** `contributions/2026-12-04_latent-reas-dyn-lean` (#3718)
- **Verification:** Python `0/0/0` (`c5a2961b489ca4fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal reasoning-step efficiency bound proving fewer latent forward steps than explicit CoT tokens (`tLat < tCoT`) strictly reduces total sequential steps across `1 <= B` queries (`B * tLat < B * tCoT`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Latent-Reasoning Step-Compression Dominance over Explicit CoT) (`0/0/0`):** exact arithmetic audit (`c5a2961b489ca4fe`).
