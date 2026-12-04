# NavOCR: A Dataset Generator for Navigation-Relevant Text Detection in Mobile Robots: Constructive Lean 4 Universal OCR-filtering precision improvement proving that removing `d` non-navigation distractor texts increases navigation precision (`r * (r + d) >= r * r` with strict inequality whenever `r >= 1` and `d >= 1`)

- **Original Paper:** Chaehyeuk Lee, Sehyeon Yoon, Sooyong Shin, Youngsun Je, Jinmyoung Lee, Seula Lee, [arXiv:2612.03322](https://arxiv.org/abs/2612.03322)
- **Date (UTC):** 2026-12-04T02:34:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d52beab2141c3539`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_navocr_text_filter.py`](src/verify_navocr_text_filter.py), [`lean/NavocrTextFilter.lean`](lean/NavocrTextFilter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaehyeuk Lee, Sehyeon Yoon, Sooyong Shin, Youngsun Je, Jinmyoung Lee, Seula Lee ([arXiv:2612.03322](https://arxiv.org/abs/2612.03322), *NavOCR: A Dataset Generator for Navigation-Relevant Text Detection in Mobile Robots*) study NavOCR: A Dataset Generator for Navigation-Relevant Text Detection in Mobile Robots.

## Our Verified Contribution

1. **Universal OCR-filtering precision improvement proving that removing `d` non-navigation distractor texts increases navigation precision (`r * (r + d) >= r * r` with strict inequality whenever `r >= 1` and `d >= 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NavOCR Distractor-Text Removal Precision Dominance Theorem) (Python `0/0/0`, `d52beab2141c3539`):** exact-Q/integer verification.
