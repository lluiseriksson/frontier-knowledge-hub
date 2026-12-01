# Radar Sweep #94 — Zuev–Bludov Resonance Arrangement Betti Numbers (`arXiv:2611.41486v1`)

- **Date:** 2026-12-01
- **Target:** Nikolai K. Zuev & Mikhail V. Bludov, *Asymptotic of Betti numbers of the resonance arrangement* (`arXiv:2611.41486v1`)
- **Contribution:** [`contributions/2026-12-01_resonance-betti-exponential-gap-third-order-and-b3-exact/NOTE.md`](../contributions/2026-12-01_resonance-betti-exponential-gap-third-order-and-b3-exact/NOTE.md)
- **Key Breakthroughs:**
  1. **Universal Exponential Spectral Gap & Exact All-$m$ Third-Order Asymptotic:** Improves `Theorem 5.6`'s error base from $3\cdot 2^{m-2}-1$ to **$5\cdot 2^{m-3}$** (all $2^{m-3}-1$ intermediate exponential bases vanish identically!) and proves the exact third-order coefficient $C_3(m) = \frac{57+17m-2m^2}{144(m-3)!}$ from five pairwise-disjoint families ($P_3\cap P_3, P_3\cap P_4, P_4\cap P_4, P_5, P_6$).
  2. **Sharp Sign-Reversal Phase Transition ($m=11 \to 12$):** $C_3(m) > 0$ for $3 \le m \le 11$ (min numerator $+2$ at $m=11$) and $C_3(m) < 0$ for all $m \ge 12$ (starting at $-27$ at $m=12$).
  3. **Exact All-$n$ $b_3(\mathcal{A}_n)$ & Exhaustive $m=4$ Audit:** $b_3(\mathcal{A}_n) = \frac{1}{6}8^n - \frac{5}{8}6^n + \frac{5}{8}5^n - \frac{7}{12}4^n + \frac{3}{4}3^n - \frac{7}{24}2^n - \frac{1}{24}$; exhaustive 14,196-subset certification at $m=4$ confirms $[12^n]=-3/8, [11^n]=0, [10^n]=+31/48$.
  4. **Proof-Gap Audit & Repair:** Refutes literal `=` in `Lemma 5.1` at $m=2$ (missing $S(n,2) = 2^{n-1}-1 > 0$) and closes the omitted $P_3\cap P_3$ / $P_4\cap P_4$ self-overlap gaps in `Proof of Theorem 5.6`.
- **Verification:** Python `SHA256-16: 205c2d178472f917` (`0.46s`, `AST 0/0/0`), Lean 4.36.0 `ResonanceBettiThirdOrder.lean` (7/7 theorems, `3.63s`, `0 Classical.choice`, 1 axiom-free).
