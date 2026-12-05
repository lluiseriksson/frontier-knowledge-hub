# Sweep #8826 — Scratchpad Complexity of Autoregressive Multiplication with Hard Attention (`arXiv:2611.35367`, Cycle #598)

- **Date:** 2026-12-05
- **Paper:** *The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention*, `arXiv:2611.35367` (`Transformer Expressivity, Circuit Complexity & Chain-of-Thought Lower Bounds`)
- **Contribution:** [#8519 — `contributions/2026-12-05_cot_multiplication_scratchpad_lb/NOTE.md`](../contributions/2026-12-05_cot_multiplication_scratchpad_lb/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8856` | **Lemma ID:** `LEM-2026-12-05-333315957`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 221 exact checks PASS (`MOD8_WIDTH_CHECKS`, `NEXTTOK_RECURRENCE_CHECKS`, `JOINT_AMP_CHECKS`, `EXPLICIT_CERT_CHECKS`); Lean 4.36.0 `CotMultiplicationScratchpadLb.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `2d913f3fabaeb8594d40d1c235bb302ee7118053a62ec353ddcbbbbe07f02ec7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Linear CoT Lower Bound & Packed-FFT Tightness (`thm:cot-avg`, `cor:icml-one-layer-linear`):** Fixed-depth causal top-$k$ attention with $H$ heads requires $\Omega(N)$ scratch tokens for exact $2N$-bit multiplication, failing at $s\le\lfloor N/(64h)\rfloor$ even with $\lfloor N/32768\rfloor$ edits, matching a 1-layer $O(N)$-scratch FFT upper bound.
**Modular Disambiguation & State Recurrence (`icml-front.tex`, `lem:nexttok`, `lem:joint`):** When $Y\ge 2^{N-2}$ ($3/4$ mass), $8Y\ge 2^{N+1}$ makes $X\bmod 8$ unique inside upper-prefix intervals; top-$k$ attention state growth obeys $V_L\le (2n)^{(1+Hk)^L}$ while joint Taylor amplification scales as $\binom{b+m}{b}\le 2^{b+m}$.
**Formal Verification (10,900-Theorem Milestone):** Proved 20 zero-axiom Lean 4 theorems plus 221 zero-float Python checks covering mod-8 interval separation, `(2n)^((1+Hk)^L)` state closed form, explicit failure thresholds, and 7/8 prefix-accuracy arithmetic.
