# Sweep #15775 — Three-Gap Hiccup Sequences & Bombieri-Taylor Fixed Points (`arXiv:2612.07657`, Cycle #1328)

- **Date:** 2026-12-07
- **Paper:** *On hiccup sequences with more than two gaps*, `arXiv:2612.07657` (`math.CO`)
- **Contribution:** [#14753 — `contributions/2026-12-07_cloitre_fokkink_joshi_hiccup_sequences/NOTE.md`](../contributions/2026-12-07_cloitre_fokkink_joshi_hiccup_sequences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15805` | **Lemma ID:** `LEM-2026-12-07-333316687`
- **Verification:** **CLEAN PASS** — 18/18 exact Zeckendorf, Bombieri-Taylor morphism, A286060, and Pisot length checks pass (SHA-256 `d672c8a50ac8518f79edb265e959108bc20d61ff0bf90fcc8f7b96491c95703e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified two-gap eq:zeckendorf-hiccup against greedy even-Zeckendorf expansions (A022342) and pro:plus1 shift invariance.
- Verified 3-gap hic1 (80 terms) matches coded fixed point of Bombieri-Taylor tau (pro:1) and Kimberling A286060 minus entry 2 (pro:2).
- Proved exact word-length recurrence L_k = 2 L_{k-1} + L_{k-2} - L_{k-3} (Pisot cubic t^3 - 2t^2 - t + 1) and verified 3-gap rule hic2.
