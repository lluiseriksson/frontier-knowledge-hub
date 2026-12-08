# Odd-Base Congruences Modulo $2^n$ & Vanishing of Complete Exponential Sums (`arXiv:2612.10539`)

- **Paper:** *On some congruence with applications to exponential sums, II* — Soon-Mo Jung (`math.NT`).
- **Core results verified:**
  1. **Exact characterization of $g^{\omega_g(2^n)/2} \pmod{2^n}$ (`Lemma 2`, `Lemma 3`, `Lemma 4`, `Theorem 2.6`):** For every $n \ge 3$ and odd $g \not\equiv 1 \pmod{2^n}$, writing $\omega_g(2^n) = \mathrm{ord}_{2^n}(g)$, we verify $2^{n-2} \mid k(k+1)$ forces the exhaustive trichotomy:
     - $g^{\omega_g(2^n)/2} \equiv -1 \pmod{2^n}$ iff $g \equiv -1 \pmod{2^n}$ (hence $\omega_g(2^n)=2$),
     - $g^{\omega_g(2^n)/2} \equiv 2^{n-1}-1 \pmod{2^n}$ iff $g \equiv 2^{n-1}-1 \pmod{2^n}$,
     - $g^{\omega_g(2^n)/2} \equiv 2^{n-1}+1 \pmod{2^n}$ otherwise.
  2. **Exact $2$-adic multiplicative order formula (`Theorem 2.7`, `Remark 1`):** Using $d(w) = v_2(w)$, verified $\omega_g(2^n) = 1$ ($n \le d(g-1)$) / $2^{n-d(g-1)}$ ($n > d(g-1)$) when $g \equiv 1 \pmod 4$, and $2$ ($n \le d(g+1)+1$) / $2^{n-d(g+1)}$ ($n > d(g+1)+1$) when $g \equiv 3 \pmod 4$, including the erratum counterexample $(g, n) = (7, 4)$ where $\omega_7(16) = 2 \neq 4\omega_7(4) = 8$.
  3. **Exact algebraic vanishing of complete exponential sums in $\mathbb Q[\zeta_{2^n}]$:** Verified $\sum_{k=1}^{\omega_g(2^n)} e^{2\pi i w g^k / 2^n} = 0$ via exact cyclotomic reduction $\pmod{x^{2^{n-1}} + 1}$ whenever the subgroup shift contains $-1$ or $2^{n-1}+1$.
- **Artifacts:**
  - Exact $2$-adic order, half-order congruence & cyclotomic exponential-sum verifier: [verify_odd_power_half_order_mod_2n.py](./verify_odd_power_half_order_mod_2n.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [OddPowerHalfOrderMod2n.lean](./lean/OddPowerHalfOrderMod2n.lean)
