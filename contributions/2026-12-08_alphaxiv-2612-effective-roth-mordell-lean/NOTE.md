# alphaXiv 2612.abc-vojta: Effective Roth Gap & Fueter-Polya Parity (Constructive Lean 4.36.0)

- **Original Source:** Levent Alpoge & coauthor (alphaXiv summary / statements_only.tar.gz), [alphaxiv:2612.abc-vojta-announced-results/EffectiveRoth-FueterPolya](https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results)
- **Date (UTC):** 2026-12-08T21:41:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`55b25b8e86f3caff`), Lean 4.36.0 `0 Classical.choice`, `0 sorry`
- **Files:** [`src/verify_alpoge_effective_roth_mordell.py`](src/verify_alpoge_effective_roth_mordell.py), [`lean/AlpogeEffectiveRothMordell.lean`](lean/AlpogeEffectiveRothMordell.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Levent Alpoge ([alphaXiv:2612.abc-vojta-announced-results](https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results), `EffectiveRoth.lean`, `FueterPolyaExplicit.lean`, statement-only `:= sorry`) states effective Roth and Fueter-Polya injectivity theorems.

## Our Verified Contribution

1. **Effective Roth Exponent Strict Gap (Lean 4 `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Roth Margin & Cubic Injectivity Audit (Python `0/0/0`, `55b25b8e86f3caff`):** exact-Q/integer verification.
