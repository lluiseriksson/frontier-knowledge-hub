# Cycle #2141 — Latent Depth Recursion Route Set Cardinality & Fix Rate (`arXiv:2612.11435`)

- **Paper:** Sanghwan Kim, Kristiyan Sakalyan, Leo Schwinn, Quentin Bouniot, Zeynep Akata, *Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs*, [`arXiv:2612.11435`](https://arxiv.org/abs/2612.11435) (`cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_latent_depth_recursion_cardinality.py`](./verify_latent_depth_recursion_cardinality.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LatentDepthRecursionCardinality.lean`](./lean/LatentDepthRecursionCardinality.lean)

## Verified Core Results
1. **Recurrent Block Route Set Enumeration (`iclr2027_conference.tex`):** Exact combinatorial verification that the set of single-block depth loops $\mathcal{R}_{\mathrm{rec}} = \{\mathrm{route}_0\} \cup \{\mathrm{route}_{s,e} : 0 \le s \le e \le L - 1\}$ has exact cardinality $|\mathcal{R}_{\mathrm{rec}}| = \frac{L(L + 1)}{2} + 1$.
2. **Execution Length & Post-Training Fix Rate (`iclr2027_conference.tex`):** Exact checks on repeated route depth $L + (e - s + 1)$ and budget/fix ratios $B, \rho_{\mathrm{fix}} \in [0, 1]$ cleanly in $\mathbb{Q}$.
