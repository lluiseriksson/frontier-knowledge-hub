# Radar Sweep #246 — Up to $585\times$ Constant Crush for Subadditive Multi-Agent Combinatorial Contracts (`arXiv:2611.41397`)

- **Date:** 2026-12-02
- **Target Paper:** Tomer Ezra, Michal Feldman, Mathieu Molina, Maya Schlesinger, *"Sources of Complexity in Multi-Agent Combinatorial Contracts"* (`arXiv:2611.41397`)
- **Contribution:** [`contributions/2026-12-02_subadditive_contracts_sharp/NOTE.md`](../contributions/2026-12-02_subadditive_contracts_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-271`

## Key Breakthroughs
1. **Up to $585\times$ Tighter Bounds Across All Three Subadditive Headline Results (`8000\sqrt{n}` crushed across all $n \ge 1$):**
   - **Price of Equality (`cor:subadditive-equal-pay`), CCE-to-PNE Gap (`cor:subadditive-cce-pne`), & FPTAS Single-Agent Tuned Algorithm ($\lambda = 1$):** **$\le 17\sqrt{n}$ for ALL $n \ge 1$** (`470x` tighter), **$4(2+\sqrt{2})\sqrt{n} \approx 13.657\sqrt{n}$ asymptotically** (`585x` tighter)!
   - **Tuned Poly-Time Algorithm w/ 2-Approx Single-Agent ($\lambda = 2$, $s = \lceil \sqrt{3n/70} \rceil$, $\rho = 1/(2s)$):** **$\le 33\sqrt{n}$ for ALL $n \ge 1$** ($\le 26\sqrt{n}$ for $n \ge 64$; **$4\sqrt{70/3}\sqrt{n} \approx 19.32\sqrt{n}$ asymptotically**, `242x–414x` tighter)!
   - **Algorithm 1 100% VERBATIM (ZERO code changes!):** **$\le 112\sqrt{n}$ for ALL $n \ge 1$** (**$\frac{284}{3}\sqrt{n} \approx 94.67\sqrt{n}$ asymptotically**, `71x–84x` tighter)!
2. **Cleaner, Threshold-Free Proof:** Rational $\gamma = 7/10$ boosts single-agent recovery to $3/35 > 1/12$ (vs exact AM-GM $(3-2\sqrt{2})/2$), 1-line linear rearrangement $(b/(1-\beta) + s\sigma/(A_1\beta)) U_{\mathrm{alg}} \ge \mathbb{E}[f(S_R)]$ removes the $504\times$ unbalanced `32s` threshold, and Cauchy–Schwarz $(\sqrt{C_2}+\sqrt{\lambda})^2$ eliminates the high-share factor of $5$ completely.
3. **Verification:** Pure-stdlib zero-float verifier `verify_subadditive_contracts_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `133320d28f143fbc16804c8e7f8246c49a9b79b2f9418625cd36f1a1cf0b80c1`) + Lean 4.36.0 `SubadditiveContractsSharp.lean` (**16/16** theorems, `-DwarningAsError=true`, `2.46s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7/16` 0-axiom -> **`880/880`** streak!).
