# Sweep #241 — The Rise of Low Precision Floating Point (`arXiv:2611.00301`)

- **Date (UTC):** 2026-12-02T06:18:49Z
- **Original authors:** Guy Lemieux & Michael L. Overton ([arXiv:2611.00301](https://arxiv.org/abs/2611.00301))
- **Contribution:** `contributions/2026-12-02_low-precision-fp-ieee754-p3109-balance-mxfp4-error-bounds-and-sidebar1-margin-repair` (#220)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 1902ed4aac83f5ea`; Lean 4.36.0 `6/6`, `0 Classical.choice`, `2` axiom-free):**
  - Universal IEEE 754 bitstring partition conservation ($2^{w+m+1}$) and IEEE P3109 signed magnitude balance around $1.0$ ($2^{k-2}-1$ below and $2^{k-2}-1$ above in `sf`, half-magnitude scaling vs OCP).
  - Complete 16-value MXFP4/NVFP4 enumeration with sharp relative errors (`1/5` on `[1,6]`, `1/3` on `[1/2,1]`) and universal $2m$-bit FMA product bounds.
  - **Author-notifiable Sidebar 1 audit & repair:** certified 16/16 accuracy of both `eqn:hiP` and `eqn:loP`, discovered exact **zero margin** ($f_1(x)=0$) on 5 non-Fibonacci inputs `{4,7,9,10,12}` in `eqn:loP`, and proved shifting $b_1 = 1 \to 1/2$ (still exact MXFP4!) yields strict symmetric margin $|f_1(x)| \ge 1/2$ on all 16 inputs.
