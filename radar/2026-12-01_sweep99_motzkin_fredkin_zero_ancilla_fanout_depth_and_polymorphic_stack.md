# Radar Sweep #99 — Gaidai et al. Colored Motzkin & Fredkin Quantum Circuits (`arXiv:2611.41818`)

- **Date:** 2026-12-01
- **Target:** Igor Gaidai et al., *Quantum Circuits for Exact Preparation of Colored Motzkin and Fredkin States* (`arXiv:2611.41818`)
- **Contribution:** [`contributions/2026-12-01_motzkin-fredkin-zero-ancilla-fanout-depth-and-polymorphic-stack/NOTE.md`](../contributions/2026-12-01_motzkin-fredkin-zero-ancilla-fanout-depth-and-polymorphic-stack/NOTE.md)
- **Key Breakthroughs:**
  1. **Zero-Extra-Ancilla Fanout-Parallel Color Stack (All $k \ge 2$ Colors, $c=\lceil \log_2 k\rceil$):** Proves $\ge h_{\max}(\ell)$ (Fredkin) and $\ge 2h_{\max}(\ell)$ (Motzkin) clean unprepared site qubits are ALWAYS free at every iteration $\ell=1..N-1$; fanout-tree parallelization cuts color-stack depth from $\Theta(cN^2)$ to $O(cN\log N)$ with zero extra qubits, compressing colored Fredkin depth by $\frac{8c}{3}\times$ ($2cN^2 \to 0.75 N^2$, $2.67\times$ at $k=2$, $5.33\times$ at $k=4$) and eliminating the $c\ge 2$ ($k\ge 3$) color-stack depth takeover in colored Motzkin ($3cN^2 \to 4.5 N^2$).
  2. **Polymorphic Lean 4 Stack Proof & Exact Area/SG Verification:** Proves 3-reversal PUSH & POP universally over arbitrary `List alpha` (`[propext]`-only), exact non-asymptotic $\sum \min(\ell, N-\ell) = \lfloor N^2/4\rfloor$ (`Eq. 18`), trapezoidal area identity (`Eq. 1 == Eq. 16`), 14 exact-Q SG unit-fidelity tests, and RDM purity $13/49$ on $|M_4^{(2)}\rangle$.
  3. **Exact Mirror-Symmetric Prefix Recurrences (`Appendix B.2`):** $|F_{n,*}| = \binom{n}{\lfloor n/2\rfloor}$ and $(n+2)|M_{n+1,*}| = 2(n+2)|M_{n,*}| + 3n|M_{n-1,*}|$.
- **Verification:** Python `SHA256-16: 78d1bf9529b840de` (`0.20s`, `AST 0/0/0`), Lean 4.36.0 `MotzkinFredkinParallelDepth.lean` (6/6 theorems, `2.04s`, `0 Classical.choice`, 2 `[propext]`-only).
