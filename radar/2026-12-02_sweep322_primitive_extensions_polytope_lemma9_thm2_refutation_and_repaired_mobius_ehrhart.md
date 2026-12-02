# Sweep #322 — Primitive Extensions in a Rational Polytope: Unconditional Refutation of Lemma 9 & Theorem 2 (Mobius Sign-Flip Error), Exact Repaired Mobius-Ehrhart Envelope & Sec 7 zeta(n-k) Audit (`arXiv:2612.02215`)

- **Date (UTC):** 2026-12-02T13:36:18Z
- **Original author(s):** Maxwell Forst ([arXiv:2612.02215](https://arxiv.org/abs/2612.02215))
- **Contribution:** `contributions/2026-12-02_primitive-extensions-rational-polytope-lemma9-thm2-refutation-and-repaired-mobius-ehrhart` (#303)
- **Verification:** Python `0/0/0` (`490602e3c2968c90`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Unconditional Zero-Axiom Refutation of Lemma 9 (`zeta_lem`) & Appendix A:** pinpoints the fatal $\mu(d)=-1$ sign-flip flaw in Appendix A lines 16 & 24 (failing already at $t=3, n=2$: $7 > 23/4$) plus four compounding integral/sign errors, and certifies minimal unconditional counterexamples in pure $\mathbb{Q}$ & zero-axiom Lean 4 at **$n=2, t=19$ ($239$)**, **$n=3, t=5$ ($115$)**, and **$n=4, t=5$ ($607$)** (with $\Theta(t^{n-1})$ blowup exceeding $+2.63\times 10^6$ at $n=4, t=197$).
  - **Explicit Refutation of Theorem 2 (`main2`) on Primitive 4-Box $\mathcal{B}_4 = [-1,1]^4$:** intended upper bound fails at **$t=5$**; even with line 101's inflated $t^2$ typo, the written bound fails at **$t=23$**.
  - **Exact Repaired Möbius–Ehrhart Envelope & Section 7 Audit:** proves $|S_n(t) - t^n/\zeta(n)| \le \frac{t}{n-1} + \sum_{\ell=2}^t ((t/\ell)^n - (t/\ell - 1)^n)$ ($\le t + 2t(H_t-1)$ for $n=2$, $\le \frac{t}{n-1} + \frac{n}{n-2}t^{n-1}$ for $n\ge 3$), restoring Theorem 1 & repairing Theorem 2 across 320 $(n,t)$ checks, and flags Section 7's $\zeta(n) \to \zeta(n-k)$ proof-text typos.
