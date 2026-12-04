# Sweep #2788 — NavOCR: A Dataset Generator for Navigation-Relevant Text Detection in Mobile Robots: Constructive Lean 4 Universal OCR-filtering precision improvement proving that removing `d` non-navigation distractor texts increases navigation precision (`r * (r + d) >= r * r` with strict inequality whenever `r >= 1` and `d >= 1`) (`arXiv:2612.03322`)

- **Date (UTC):** 2026-12-04T02:34:47Z
- **Original author(s):** Chaehyeuk Lee, Sehyeon Yoon, Sooyong Shin, Youngsun Je, Jinmyoung Lee, Seula Lee ([arXiv:2612.03322](https://arxiv.org/abs/2612.03322))
- **Contribution:** `contributions/2026-12-03_navocr-text-filter-lean` (#2713)
- **Verification:** Python `0/0/0` (`d52beab2141c3539`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal OCR-filtering precision improvement proving that removing `d` non-navigation distractor texts increases navigation precision (`r * (r + d) >= r * r` with strict inequality whenever `r >= 1` and `d >= 1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NavOCR Distractor-Text Removal Precision Dominance Theorem) (`0/0/0`):** exact arithmetic audit (`d52beab2141c3539`).
