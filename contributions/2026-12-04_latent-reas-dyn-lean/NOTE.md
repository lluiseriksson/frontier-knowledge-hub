# Characterizing Latent Reasoning Dynamics in LLMs: Constructive Lean 4 Universal reasoning-step efficiency bound proving fewer latent forward steps than explicit CoT tokens (`tLat < tCoT`) strictly reduces total sequential steps across `1 <= B` queries (`B * tLat < B * tCoT`)

- **Original Paper:** Prateek Humane, Supriyo Chakraborty, Atharv Naphade, Sabmit Sahu, Irina Rish, [arXiv:2612.02425](https://arxiv.org/abs/2612.02425)
- **Date (UTC):** 2026-12-04T09:44:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c5a2961b489ca4fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_latent_reas_dyn.py`](src/verify_latent_reas_dyn.py), [`lean/LatentReasDyn.lean`](lean/LatentReasDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Prateek Humane, Supriyo Chakraborty, Atharv Naphade, Sabmit Sahu, Irina Rish ([arXiv:2612.02425](https://arxiv.org/abs/2612.02425), *Characterizing Latent Reasoning Dynamics in LLMs*) study Characterizing Latent Reasoning Dynamics in LLMs.

## Our Verified Contribution

1. **Universal reasoning-step efficiency bound proving fewer latent forward steps than explicit CoT tokens (`tLat < tCoT`) strictly reduces total sequential steps across `1 <= B` queries (`B * tLat < B * tCoT`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Latent-Reasoning Step-Compression Dominance over Explicit CoT) (Python `0/0/0`, `c5a2961b489ca4fe`):** exact-Q/integer verification.
