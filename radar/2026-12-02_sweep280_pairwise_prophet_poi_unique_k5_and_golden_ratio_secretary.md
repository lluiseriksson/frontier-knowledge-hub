# Sweep #280 — Price of Ignorance in Pairwise-Independent Prophet Inequalities (`arXiv:2612.01408`)

- **Date (UTC):** 2026-12-02T08:56:01Z
- **Original authors:** Shaza Abdallah & David Wajc ([arXiv:2612.01408](https://arxiv.org/abs/2612.01408))
- **Contribution:** `contributions/2026-12-02_pairwise-prophet-poi-unique-k5-525-1109-sos-cubic-and-golden-ratio-secretary` (#259)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 1896179c81700fbf`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Universal Lean proof that $k=5$ (`525/1109`) is the unique global integer maximizer of Abdallah–Wajc's pairwise-independent upper-bound family for all $k\ge 2$ via $(k-5)(59k^3-289k^2+189k-105)\ge 0$, plus full finite-$q$ backward-induction audit.
  - Global SOS monotonicity $3N'(S)=(3S-4)^2+2\ge 2>0$ with certified rational bracket $c(S_*)\in(0.4391, 0.4392) > 0.439$, exact golden-ratio closed form $\alpha_{\mathrm{PS}}^*=(\varphi+2\ln\varphi-\ln 2)^{-1}\in(0.52985, 0.52986)>0.529$, and universal Bonferroni pairwise identity.
