# Sweep #187 — Odd-Height Möbius Band Bijection, Trivariate Partition Functions & $n=1$ Chebyshev Closure (`arXiv:2611.38502`)

- **Source:** David Perkinson, *A Bijection for Domino Tilings of the Möbius Band* (`arXiv:2611.38502`).
- **Contribution:** [`contributions/2026-12-01_mobius-domino-odd-height-bijection-trivariate-and-n1-closure/NOTE.md`](../contributions/2026-12-01_mobius-domino-odd-height-bijection-trivariate-and-n1-closure/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-211`
- **Headline results:**
  1. **Even-height trivariate upgrade & Alternating-Seam Rectangle Theorem:** $Z^{\mathrm{mob}}_{2m,2n}(x,y,z) = \sum_T x^{h(T)} y^{v(T)} (1+z^2/x^2)^{k(T)}$, specializing at $z=ix$ to $\sum_S y^{v(S)} (-1)^{\operatorname{seam}(S)/2} = y^m Z^{\mathrm{rect}}_{2m,2n-1}(1,y)$.
  2. **Complete Odd-Height Möbius Band Bijection Theorem ($(2m-1)\times 2n$):** Proved via the unique center seam cycle $C_0$ through $(m,n)$ + Double-Parity Cancellation Theorem (both same-side and cross-board paired cycles have opposite endpoint colors), giving $Z^{\mathrm{mob}}_{2m-1,2n}(x,y,z) = \sum_T x^{h(T)} y^{v(T)} (1+z/x)(1+z^2/x^2)^{(|B(T)|-1)/2}$ and exact signed-seam vanishing.
  3. **$n=1$ Chebyshev/Lu–Wu closure:** $M_{2m,2}(1) = U_m(2)-U_{m-1}(2) = \prod_{r=1}^m (2+4\cos^2(r\pi/(2m+1)))$, completing Perkinson Section 5's Pfaffian-free Lu–Wu proof for $n=1$, plus $M_{2m-1,2}(z)=(1+z)U_{m-1}((3+z^2)/2)$.
  4. **Exact odd-width obstruction** on $2\times 3$ and $4\times 3$.
- **Verification:** Zero-float Python verifier (`AST 0/0/0`, `0.22s`, `SHA256-16: 728d6b99bf67ec26`, `OVERALL: ALL PASS`); Lean 4.36.0 `MobiusDominoSharp.lean` (`7/7`, `0 Classical.choice`, `1` axiom-free + `2` `[propext]`-only).
