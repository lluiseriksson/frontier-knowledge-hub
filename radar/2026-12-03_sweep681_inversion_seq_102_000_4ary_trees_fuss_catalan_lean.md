# Sweep #681 — (102, 000)-Avoiding Inversion Sequences & Full 4-Ary Trees: Constructive Lean 4 Structural 4-Ary Tree Leaf Law, Zero-Axiom [] 3-Fuss-Catalan Kernel & Sharp Length Ceiling 2m - 1 (`arXiv:2612.03228`)

- **Date (UTC):** 2026-12-03T05:43:57Z
- **Original author(s):** Soon-Yi Kang, Sangwook Kim, Seonkyung Kim & Seunghyun Seo ([arXiv:2612.03228](https://arxiv.org/abs/2612.03228))
- **Contribution:** `contributions/2026-12-03_inversion-seq-102-000-4ary-trees-fuss-catalan-lean` (#663)
- **Verification:** Python `0/0/0` (`5339f996e3cb2e2f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Structural `Tree4` Leaf Law & Zero-Axiom `[]` 3-Fuss-Catalan Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `leaves(T) = 3n + 1` for all full 4-ary trees, zero-axiom `F_3(0..5) = [1,1,4,22,140,969]`, and sharp `m <= len <= 2m - 1`.
  - **Exhaustive `(102, 000)` Enumeration (`n = 1..9`) & Forest Convolution Audit (`0/0/0`):** matches `F_3(1..5) = [1, 4, 22, 140, 969]` directly from brute-force inversion-sequence generation.
