# PvP: Intent-Conditioned Anomaly Detection Against Tool Poisoning Attacks in Agentic AI: Constructive Lean 4 Universal Intent-Anomaly Margin Separation proving any benign tool call `sBen <= tau` and poisoned tool invocation `tau < sAdv` satisfy strict separation `sBen < sAdv` with additive gap decomposition `(tau - sBen) + (sAdv - tau) = sAdv - sBen`

- **Original Paper:** Max de Leeuw, Cristoffer Leite, Indika Kumara, [arXiv:2612.05593](https://arxiv.org/abs/2612.05593)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45dad90ed1b6d73d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pvp_tool_poison.py`](src/verify_pvp_tool_poison.py), [`lean/PvpToolPoison.lean`](lean/PvpToolPoison.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Max de Leeuw, Cristoffer Leite, Indika Kumara ([arXiv:2612.05593](https://arxiv.org/abs/2612.05593), *PvP: Intent-Conditioned Anomaly Detection Against Tool Poisoning Attacks in Agentic AI*) study PvP: Intent-Conditioned Anomaly Detection Against Tool Poisoning Attacks in Agentic AI.

## Our Verified Contribution

1. **Universal Intent-Anomaly Margin Separation proving any benign tool call `sBen <= tau` and poisoned tool invocation `tau < sAdv` satisfy strict separation `sBen < sAdv` with additive gap decomposition `(tau - sBen) + (sAdv - tau) = sAdv - sBen` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PvP Intent-Conditioned Tool-Poisoning Anomaly Margin Separation) (Python `0/0/0`, `45dad90ed1b6d73d`):** exact-Q/integer verification.
