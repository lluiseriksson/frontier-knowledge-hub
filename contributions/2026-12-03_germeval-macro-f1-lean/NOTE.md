# OOM@GermEval Shared Task 2026: Classical ML, ModernGBERT, and Few-Shot LLMs for German Offensive Language Detection: Constructive Lean 4 Universal Macro-F1 ceiling theorem proving complete collapse on the minority offensive class (`fOff = 0`) caps 2-class Macro-F1 at `<= 50%` (`fOff + fNon <= d` whenever `fNon <= d`)

- **Original Paper:** Henri Fröhlich, Marinus Holitschke, Matej-David Minar, Paula Wimmer, Tibah Hussein, [arXiv:2612.04010](https://arxiv.org/abs/2612.04010)
- **Date (UTC):** 2026-12-04T02:34:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3ac79539ca1b537`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_germeval_macro_f1.py`](src/verify_germeval_macro_f1.py), [`lean/GermevalMacroF1.lean`](lean/GermevalMacroF1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henri Fröhlich, Marinus Holitschke, Matej-David Minar, Paula Wimmer, Tibah Hussein ([arXiv:2612.04010](https://arxiv.org/abs/2612.04010), *OOM@GermEval Shared Task 2026: Classical ML, ModernGBERT, and Few-Shot LLMs for German Offensive Language Detection*) study OOM@GermEval Shared Task 2026: Classical ML, ModernGBERT, and Few-Shot LLMs for German Offensive Language Detection.

## Our Verified Contribution

1. **Universal Macro-F1 ceiling theorem proving complete collapse on the minority offensive class (`fOff = 0`) caps 2-class Macro-F1 at `<= 50%` (`fOff + fNon <= d` whenever `fNon <= d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GermEval Offensive-Language Macro-F1 Minority-Collapse Ceiling Theorem) (Python `0/0/0`, `a3ac79539ca1b537`):** exact-Q/integer verification.
