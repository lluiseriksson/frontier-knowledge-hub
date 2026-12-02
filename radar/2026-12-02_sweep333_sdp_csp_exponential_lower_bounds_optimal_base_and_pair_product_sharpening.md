# Sweep #333 — Exponential SDP Lower Bounds for CSPs: Optimal-Base Noise Splitting (4.5^p / 7.53^p), Pair-Product Falling-Factorial Sharpening (4->sqrt8) & Combined 25.45^{d/8} Gain (`arXiv:2612.02300`)

- **Date (UTC):** 2026-12-02T14:41:24Z
- **Original author(s):** Pravesh K. Kothari & Andrew D. Lin ([arXiv:2612.02300](https://arxiv.org/abs/2612.02300))
- **Contribution:** `contributions/2026-12-02_sdp-csp-exponential-lower-bounds-optimal-base-and-pair-product-sharpening` (#314)
- **Verification:** Python `0/0/0` (`f72da3e91b0ae50c`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free + `1` `[propext]`-only)
- **Key verified results:**
  - **Optimal-Base Sharpening of Lemma `thm:factorize` ($4.5^p$ for All $p \ge 2$, Asymptotic $(4e\ln 2)^p > 7.53^p$):** generalizing $\theta = c^{-1/p}$ ($c \in (1, 4)$) and exploiting concavity at $c = 3$ certifies $2e(1 - 3^{-1/p}) > \frac{9}{2p}$ for all $p \ge 2$ (plus exact $p=1$ audit $2/e + 1/4 < 1$ and exact tightness $1/4$ of matrix-variance contraction).
  - **Symmetric Pair-Product Sharpening of Lemma `lem:matrix2` ($4 \to \sqrt{8}$):** proves universally in Lean 4 (`falling_fact_sq_ge_geom`) that $\prod_{k=0}^{p-1}(h-k) \ge (h(h-p+1))^{p/2} \ge (d/\sqrt{8})^p$, gaining $(\sqrt{2})^p$ with zero Stirling approximation.
  - **Combined Exponential Sharpenings of Theorems `thm:key-technical` & `thm:cspbound`:** improves Theorem `thm:key-technical`'s base by $9/\sqrt{2} > 6.36$ and, using exact $p = d/4$ when $4 \mid d$ (Theorem `thm:mainformal`), improves Theorem `thm:cspbound`'s base from $\varepsilon B$ to $18\sqrt{2}\,\varepsilon B > 25.45\,\varepsilon B$.
