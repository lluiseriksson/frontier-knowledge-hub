# Sweep #335 — L_infty-Norm Contraction Algorithm: Exact Depth-Base Optimality, k=4 Sharpening (d^60->d^50, s^1295->s^1085) & Global Query Optimum k=7 (d^60->d^41, -31.7%) (`arXiv:2612.02217`)

- **Date (UTC):** 2026-12-02T14:41:24Z
- **Original author(s):** John Fearnley ([arXiv:2612.02217](https://arxiv.org/abs/2612.02217))
- **Contribution:** `contributions/2026-12-02_linf-norm-contraction-depth-base-optimality-and-exponent-sharpenings-d41-s1085` (#316)
- **Verification:** Python `0/0/0` (`b18130ecbc64eb46`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `4` axiom-free)
- **Key verified results:**
  - **Exact Depth-Base Optimality (`lem:base-case`):** proves universally in Lean 4 (`depth_base_optimality_identity`) that $\beta(b,M)=\sqrt{1+M}/(1+bM)$ is uniquely maximized at $M^*=1/b-2$ with $\beta^*(b)=1/(2\sqrt{b(1-b)})$.
  - **Exact $k=4$ Sharpening (`O(d^60)->O(d^50)`, `O(s^1295)->O(s^1085)`):** keeping the identical $k=4$ bettor pool and 15-partition LP bound verbatim, exact rationals ($b=9/50, M=3, \beta=100/77, q=17/100, \gamma=1/20, c=2^{-19}, r=445{,}001$) certify every Appendix B inequality in pure $\mathbb{Q}$ and ZERO-AXIOM Lean 4 (`445001 * 77^50 < 100^50`), removing 10 powers of $d$ and 210 powers of $s$.
  - **Global Query-Complexity Optimum $k=7$ (`O(d^60)->O(d^41)`, `-31.7%`):** exact rationals ($b=3/25, M=65/16, \beta=180/119, q=108/1000, \gamma=1/11, r=22{,}000{,}001$) certify `22000001 * 119^41 < 180^41` in ZERO-AXIOM Lean 4, explaining why $k=4$ minimizes bit complexity while $k=7$ minimizes query complexity; plus Section 4 grid-width sharpening ($/13$ vs $/16$).
