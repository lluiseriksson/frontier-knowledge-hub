# Sweep #3781 — Zero-Float Sturm Certification & Constructive Lean 4 Proof of Strict Genus-Polynomial Interlacing for Iterated 3-Wheels and 3-Prisms (`arXiv:2612.06072`)

- **Date:** 2026-12-04
- **Paper:** Shi-Mei Ma, *Interlacing of genus polynomials for iterated 3-wheels and 3-prisms*, `arXiv:2612.06072` (`math.CO`)
- **Contribution:** [#3680 — `contributions/2026-12-04_iterated_3wheel_3prism_genus/NOTE.md`](../contributions/2026-12-04_iterated_3wheel_3prism_genus/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3804` | **Lemma ID:** `LEM-2026-12-04-333315647`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`6057 ms`, SHA-256 `a5837c82db3b949d5a00faa7e937ada4b5b77fc0fd3819e94c2106265e4128ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Shared Characteristic Polynomial & Matrix Equivalence ($M_8$ vs. $M$):** Certifies over $\mathbb{Z}[x]$ that Stahl's prism matrix $M_8$ and Poshni–Khan–Gross's wheel matrix $M$ share the identical characteristic polynomial $\lambda^3 - (1+144x)\lambda^2 - 54x(2-29x+306x^2)\lambda + 5832x^3(1-11x)$, plus all Lemma 3.1–3.2 row/elimination identities and `M_8^(n-1) v_8 = (54 P_{n-1}, H_n, W_n)^T` (`n = 1..15`).
2. **Constructive Sum-of-Squares Diagonal Dominance & All-$n$ Alternation at $-1/10$:** Proves Lemma 2.2's strict diagonal dominance via $4\cdot 972(17q^2+51pq+972p^2) = (1944p+51q)^2 + 63495q^2 > 0$, proves by full induction for ALL $n \ge 1$ that $-W_{n+1}(-1/10)/W_n(-1/10) > 7$ (margin $83/8750$), and certifies $-11/100 < c < -105/1000 < d < -1/10$ plus exact first prism alternation failure at $n = 15$ (`floor(P_14)=1408265642, floor(P_15)=16778236279`).
3. **Zero-Float Sturm Strict Interlacing ($n = 1..10$) & Log-Concavity ($n = 1..25$):** Exact rational Sturm chains + bisection certify simple negative zeros and all strict interlacing chains $W_n \prec P_n \prec W_{n+1}$, $(1+10x)W_n \prec W_{n+1}$, $54P_{n-1} \prec H_n \prec W_n$, $W_n \prec f_n \prec P_n$, $g_n \prec f_n$, and zero-free gap $[d, -1/10]$ (`n = 1..10`), plus coefficientwise dominance & Newton log-concavity up to $n = 25$ (degree `38`).
