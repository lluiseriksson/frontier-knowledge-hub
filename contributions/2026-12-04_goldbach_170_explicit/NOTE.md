# Audit & Verification Note — arXiv:2612.04463

**Title:** An explicit threshold for $1+1.70$ in Goldbach's problem and a bound for all even integers  
**Authors:** Zihao Guo, Nero Ziyu Li, Zhengwang Luo, Zihao Shen & Ziang Yan (*Our Proof* project)  
**arXiv ID:** `arXiv:2612.04463` (`math.NT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #323 (Sweep `#4697`, Contrib `#4595`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — every explicit rational sieve comparison, exact 41-digit fraction subtraction, $\operatorname{arctanh}$ $\log(1/b)$ geometric-tail enclosure, cutoff error allowance, $N_0 = E_7(14000)$ threshold arithmetic, and all-even $1 + 1.9996$ witness check out with zero mathematical errors found.

Key components audited and independently re-verified (`main.tex`, 2,938 lines):
1. **Eight-Band Signed Chen Sieve & Endpoint Separation (`Section 2`, `Prop 2.2`, `Thm 2.4`):**
   - Sums of the 13 table entries (`205974261198406510957 * 10^-20`) plus fifth-stage rational estimate $\frac{1}{5}\big(\frac{202907752939207}{10^{17}}+\frac{317417617943506443189}{2^{79}}-.002316958862\big) + \frac{97808992807}{10^{15}} - 10^{-5}$ exceed $.00013525740614366702$, giving total $D_{1,2}(N)/H_N > 2.05987786939020877659$.
   - Exact 23-term $\operatorname{arctanh}\frac{1-b}{1+b}$ Taylor + geometric tail enclosure confirms the sharp separation between $b=0.737365561$ (margin $\in [-2.760755652, -2.760755651]\cdot 10^{-9}$) and $b=0.737365562$ (margin $\in [+6.408362163, +6.408362164]\cdot 10^{-9}$).
   - 12-band comparison at $b=0.7077$ verifies $2.30338140 - 6.66120\log(1/.7077) > .00037139$.
2. **Explicit $1 + 1.699998$ Theorem at $N \ge E_7(14000)$ (`Section 3`, `Thm 3.7`):**
   - For $b = \frac{349999}{500000} = 0.699998$, $\frac{b}{1+b} = \frac{349999}{849999} > .41175$.
   - Exact 7th/8th-layer ordered savings total $873719630599/10^{15}$, giving upper-sieve ceiling `6.633776680679` and cutoff error $2\cdot 10^{-5} + 10^{-6} + \frac{3\cdot 10^{-7}}{18}\cdot 739.3281823 < \frac{1}{25000}$.
   - Exact 41-digit fraction subtraction $\frac{37266458018213287132414810713903145151123}{1575\cdot 10^{37}}$ exceeds the 14-digit rounded lower bound `(94.34639926988061 - 50.61008897929524 - 1.14535255548448)/18 - 1/25000` by exact gap $\frac{8382414810713903145151123}{1575\cdot 10^{37}} \approx 5.322\cdot 10^{-16}$; subtracting `6.633776680679 * log(500000/349999)` lands strictly in $(3439258/10^{12}, 3439259/10^{12})$ for both bounds.
   - At $N = E_7(14000) = 10^{E_6(14000)}$, the unique odd prime factor is $5$, so $C_N = \frac{5-1}{5-2}C_2 = \frac{4}{3}C_2 > 2.98069\cdot 10^{-6}\frac{N}{(\log N)^2}$.
3. **Global $1 + 1.9996$ Bound for All Even Integers $N \ge 4$ (`Section 4`, `Thm 4.1`):**
   - Exact factor check on `100 = 79 + 3*7` ($3^{2500} < 7^{2499}$, so $\log_7 3 < 2499/2500$) and finite-range margin $1 - 0.998870632 = 0.001129368$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_goldbach_170_explicit.py`):**
   - Pure stdlib `int` & `fractions.Fraction`; emits deterministic SHA-256 `certificates/goldbach_170_explicit_cert.json` (`OVERALL: ALL PASS`).
2. **Lean 4.36.0 Formalization (`lean/Goldbach170Explicit.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
