# Sweep #845 — Constructive General $K$-Root Dvoretzky–Motzkin Cyclic Lemma, Sharp Unveiling Variance Bounds & Exact $\mathbb{Q}(\sqrt{17})$ Normalizer Bias (`arXiv:2612.02661`)

- **Date:** 2026-12-03
- **Paper:** Francis Durand, *Entropic sampling of exact-size context-free trees in linear time* (`arXiv:2612.02661`, `cs.DM`)
- **Contribution:** [`contributions/2026-12-03_entropic_tree_unveiling_sharp/NOTE.md`](../contributions/2026-12-03_entropic_tree_unveiling_sharp/NOTE.md)
- **Exact Verifier:** [`verify_entropic_tree_unveiling_sharp.py`](../contributions/2026-12-03_entropic_tree_unveiling_sharp/src/verify_entropic_tree_unveiling_sharp.py) (`OVERALL: ALL PASS`, `137 ms`, zero-float, SHA-256 `e6d27967ab6ad34d...`)
- **Lean 4.36.0 Proof:** [`EntropicTreeUnveilingSharp.lean`](../contributions/2026-12-03_entropic_tree_unveiling_sharp/lean/EntropicTreeUnveilingSharp.lean) (`20/20` theorems, `5.23 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Summary of Sharp Results
1. **Constructive General $K$-Root Dvoretzky–Motzkin Cyclic Lemma (`DM47`):** Full zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof (`dvoretzky_motzkin_cyclic_lemma_general_K`) that every bridge $w$ with steps $\ge -1$ and sum $-K$ ($K \ge 1$) has exact count $K$ of good forest-word rotations, via discrete downward IVT + first-hit characterization; verified exhaustively on `4,214` bridges.
2. **Sharp $2\times$–$4\times$ Hypergeometric Split Variance Bound & Exact Forward Chebyshev Law:** Proved $r(c-r)/(c-1) \le c^2/(4(c-1)) \le c/2$ (beating Sec. 4.2's bound $c$ by $2\times$–$4\times$) and exact $(2g+2)/(g+3)^2 \le 1/4$ with unique equality at $g=1$, plus exact multivariate hypergeometric & anticipated-acceptance bijections.
3. **Exact Cauchy–Schwarz Normalizer Bias & $\mathbb{Q}(\sqrt{17})$ Running-Example Law:** Proved SOS normalizer defect $2A_+(M(x)-M_{\mathrm{Spo}}(x)) = A_+A_- - A_0^2 \ge 0$ (Remark 5.2), exact running-example conditioned moments $\mathbb{E}[\tilde{u}]=(51-5\sqrt{17})/16$, $\sigma^2=(147\sqrt{17}-565)/128$, exact profile-law check for $n=1..12$, and the $O(\log^2 n)$ vs $\Theta(\log^3 n)$ profile-entropy dimension dichotomy.
