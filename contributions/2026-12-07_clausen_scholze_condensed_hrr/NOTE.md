# Condensed Mathematics and Complex Geometry (arXiv:2605.11731)

- **Authors:** Dustin Clausen, Peter Scholze (`math.AG`, `math.NT`)
- **Pure-stdlib zero-float verifier:** [verify_clausen_scholze_condensed_hrr.py](verify_clausen_scholze_condensed_hrr.py) — `239/239` exact-Q checks pass (`CERT_SHA256=28a676817f6b66b5c4810aa77fc94c5aa56ef4d767654b159ce7937a8dee69d4`).
  - Computes exact Bernoulli/Todd series $\mathrm{td}(t) = t/(1-e^{-t})$ and verifies Theorem `thm:GHRRfinal` (Hirzebruch-Riemann-Roch $\int_{\mathbb{P}^n} \mathrm{ch}(\mathcal{O}(m))\mathrm{td}(T_{\mathbb{P}^n}) = \binom{m+n}{n}$ for $n=1\dots 6, m=-7\dots 8$), Serre duality parity, vanishing bands $-n \le m \le -1$, exponential identity `Prop. prop:refinedchernextendschern`, Koszul $K_0$ exactness, and $\ell^1 / \ell^2$ separation underlying non-analyticity of Radon measures on $\mathbb{R}$.
- **Lean 4.36.0 kernel:** [ClausenScholzeCondensedHrr.lean](lean/ClausenScholzeCondensedHrr.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
