# Sweep #284 — Ramsey Numbers of Sparse Graphs: Author-Notifiable `16 -> 12` Edge Exponent & $\lambda=1/2$ Sharpening (`arXiv:2612.02430`)

- **Date (UTC):** 2026-12-02T09:28:57Z
- **Original authors:** Nemanja Draganić & Benny Sudakov ([arXiv:2612.02430](https://arxiv.org/abs/2612.02430))
- **Contribution:** `contributions/2026-12-02_ramsey-sparse-many-cliques-16-to-12-edge-exponent-and-lambda-half-sharpening` (#264)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 651f107887cdba9d`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable `16 -> 12` cut in `thm:edges` & `32 -> 24` in `thm:multiplicity`:** setting $d=\lfloor\sqrt{m/2}\rfloor, u=\lfloor m/(d+1)\rfloor, q=u+4d$ gives exact cancellation $(u+q)(u+q-1)/(q-2d)=4(u+2d)-2$ and the floor-rounding miracle $(u+2d)^2<8m$, combining with $4\cdot 2^t>(t+1)^2$ and $512<529$ to prove $r_k(H)\le k^{12k\sqrt{m}}$ (25% exponent cut, saving $k^{4k\sqrt{m}}$; asymptotic optimum $8\sqrt{2}$) and $c_{H,k}\ge k^{-24km^{3/2}}$.
  - **Active-threshold optimization $\lambda=1\to 1/2$:** $4(1+\lambda)^3-27\lambda=(2\lambda-1)^2(\lambda+4)\ge 0$ slashes `thm:cliques` constant to $C(4\Delta,\Delta,1/2)$ (`9/8` at $\Delta=1$, `81/640 < 1/7` at $\Delta=2$, `2187/573440 < 1/262` at $\Delta=3$), cutting `thm:offdiag` in half (`2n -> n`) for $\Delta\ge 2$ and eliminating the factor $k$ in `thm:degree` for $k\le 7$ ($\Delta=2$), $k\le 262$ ($\Delta=3$), plus universal optimality of $q=4\Delta$ and $\{4\Delta-1,4\Delta\}$.
