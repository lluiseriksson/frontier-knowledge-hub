# Cycle #474 — arXiv:2611.28529 (`General-purpose language models are neurosymbolic reasoners able to annotate proteins from sequence`)

**Authors:** Christopher J. Mungall, Marcin P. Joachimiak (Lawrence Berkeley National Laboratory)
**Source:** [arXiv:2611.28529](https://arxiv.org/abs/2611.28529) (`manuscript.tex`)

## Key Findings & Independent Verification

1. **Exact Combinatorial & Fisher Decoy Specificity Audit (`tab:positions`, `tab:decoy`, `sec:2.2`):**
   - Verified all `60`-mutant position-naming sums in `tab:positions`: `Fable 5.2 = 57/60` (`20+20+17`), `Opus 5.5 = 47/60` (`19+13+15`), `Gemini 4 Neon = 47/60` (`20+16+11`), and `Opus 4.6 = 21/60` (`18+1+2`).
   - Computed exact hypergeometric/Fisher $2\times 2$ tail probabilities in pure arbitrary-precision `Fraction` arithmetic on `tab:decoy` (`58` catalytic mutants vs `58` matched non-annotated decoys): `Fable 5.2` (`3/58` vs `58/58` active) has $p < 10^{-26}$ and `Opus 5.5` (`8/58` vs `58/58`) has $p < 10^{-21}$, contrasting sharply with `Opus 4.6 (low)` (`45/58` vs `50/58`, $p > 0.2$).
   - Verified YrfG/ENV9 curated-site sensitivity (`18 = 20 - 2` remaining enzymes): `17/18` active-site mutant recall for Fable 5.2 / Opus 5.5 and `12/18` for Neon.
2. **Exact Denominator Reconstruction of Next-Residue & Thinking-Split Tables (`tab:next`, `sec:2.4`):**
   - Reconstructed exact integer numerators over `136` cut points (`68` families $\times 2$, and `135` shuffled for Neon) across all 6 rows of `tab:next` (`25.0% = 34/136`, `41.2% = 56/136`, `16.9% = 23/136`, `19.1% = 26/136`, `5.1% = 7/136`, `8.8% = 12/136`, `10.4% = 14/135`), plus exact observational thinking-vs-non-thinking partitions (`22/38 + 12/98 = 34/136` for Fable 5.2 low; `16/43 + 10/93 = 26/136` for Opus 5.5 high; `0/15 + 10/121 = 10/136` for Fable shuffled).
3. **12-Protein Structure Re-Aggregation, Pfam Specificity & Audit Notes (`tab:feat`, `tab:structure`, `tab:perprotein`):**
   - Aggregated all `12` individual unmatched PDB entries in `tab:perprotein` (`37QB`..`10CW`) directly over $\mathbb{Q}$ and compared exact means against `tab:structure`: confirmed exact contact precision means (`36.6%` Fable 5.2, `19.0%` Opus 5.5, `28.4%` Neon), reconciled single-decimal `Q3` means (`76.3%`, `73.4%`, `69.0%` from integer-rounded per-protein entries), verified Pfam boundary & shuffled-decoy error rates (`1/60`, `0/60`, `0/60` vs `28/60` for Opus 4.6), and noted minor chance-baseline rounding (`2%` line 405 vs `1.8%` line 630).
