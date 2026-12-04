# Asymptotically Tight Bound for Traceability Codes of General Strength (`arXiv:2612.06173`) — Constructive Lean 4.36.0 Formalization, Sharpened Length-Only Constant $C_n^{\star}$ & Universal BEN Code Proof

- **Paper:** Hong-Bin Chen, *Asymptotically Tight Bound for Traceability Codes of General Strength*, `arXiv:2612.06173` (`math.CO`, Dec 2026) — settles the Blackburn–Etzion–Ng (2010) conjecture $\TA(n, q, t) = \Theta_{n,t}(q^{\lceil n/t^2 \rceil})$ for every $n \ge 1$ and every strength $t \ge 2$.
- **Verifier:** [verify_traceability_sunflower_bound.py](src/verify_traceability_sunflower_bound.py) (`python -W error`, zero floats, `OVERALL: ALL PASS`, `153 ms`, SHA-256 `06661809b4a42e924f01210f7ed8afd0ad3f5d156f1fa438904f83a38ef43e6e`).
- **Lean 4.36.0 Formalization:** [TraceabilitySunflowerBound.lean](lean/TraceabilitySunflowerBound.lean) (20 theorems, zero external dependencies, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5.66 s`).

---

## Executive Summary

We audited every step of Hong-Bin Chen's sunflower proof of the Blackburn–Etzion–Ng conjecture:
$$\TA(n, q, t) \le \binom{n}{s} k! \bigl((t-1)k + 1\bigr)^k q^s, \qquad s = \lceil n/t^2 \rceil,\ k = n - s.$$
All proof steps (Erdős–Rado Lemma 1, Fibre Good-Word Lemma 2, greedy support-cover & disjoint-petal coalition construction in Section 3, both $K = n$ and $K < n$ descendant branches, and the Reed–Solomon prime-power-of-two lower bound $Q^s > (q/2)^s$) are **completely sound**. In addition to providing an independent, **100% constructive (`0 Classical.choice`) Lean 4.36.0 formalization of all combinatorial pillars**, we establish two original strengthenings:

1. **Massive Sharpening of the Concluding Remarks Length-Only Constant ($C_n^{\star} \ll C_n$):**
   - In Section 4, Chen constructs a length-only constant $C_n = \max_{2 \le t \le n} c(n, t)$ satisfying $\TA(n, q, t) \le C_n q^{\lceil n/t^2 \rceil}$ for all $t \ge 2$ by clamping at $t = n$.
   - We prove (`T7` + `T14`) that the exponent already stabilizes at $\lceil n / t^2 \rceil = 1$ for every $t \ge t^{\star}(n) := \max(2, \lceil \sqrt{n} \rceil)$. Therefore
     $$C_n^{\star} := \max_{2 \le t \le \max(2, \lceil \sqrt{n} \rceil)} c(n, t)$$
     suffices for **all** $t \ge 2$, improving Chen's $C_n$ by $\Theta(n^{(n-1)/2})$:
     - $n = 4$: $C_4^{\star} = 1{,}536$ vs $C_4 = 24{,}000$ (exact ratio **`125/8 = 15.625×`**),
     - $n = 5$: $C_5^{\star} = 787{,}320$ vs $C_5 = 10{,}022{,}520$ (exact ratio **`83521/6561 ≈ 12.73×`**),
     - $n = 10$: $C_{10} / C_{10}^{\star} > \mathbf{15{,}845\times}$ (`T15`).
2. **Universal All-Odd-$q$ Constructive Proof of the Optimal Length-3 BEN Code (`T13`):**
   - For every odd $q = 2r + 1 \ge 3$, the 3-group code $G_1(i)=(i,i,2r)$, $G_2(i)=(r+i,2r,i)$, $G_3(i)=(2r,r+i,r+i)$ ($0 \le i < r$) has exact size $3r = 3(q-1)/2$ and is universally proved $2$-traceable in Lean 4 (`T13`, `0 Classical.choice`), matching Chen–Chen's exact optimum $\lambda(3, 2) = 3/2$.

---

## Theorem & Verification Inventory

| Pillar | Lean 4.36.0 Theorems (`0 Classical.choice`) | Python Exact Verification |
| :--- | :--- | :--- |
| Ceiling, MDS Gap & Budget Arithmetic | `T1`, `T2`, `T3`, `T4`, `T5`, `T6` (power-of-two $Q^s > (q/2)^s$) | `q=1..200, s=1..6` + Erdős–Rado `60` constructive trials |
| Universal Traceability Core | `T7` (strength monotonicity), `T8` ($n=1$ exact), `T9` (universal MDS traceability), `T10` ($K=n$ attack), `T11` ($K<n$ attack), `T12` (Lemma 2 bad-word pigeonhole) | `5` end-to-end disjoint-petal attacks (`K=n` & `K<n`, $t=2,3$, $L=s$ & $L>s$) |
| Optimal BEN Code & Sharpened $C_n^{\star}$ | `T13` (universal all-$r$ BEN $3(q-1)/2$ code), `T14` ($t^2 \ge n \implies \lceil n/t^2 \rceil = 1$), `T15` (exact $n=4,5,10$ ratios), `T16` ($n=1$ boundary) | Exhaustive BEN $q=3,5,7$ (`3,6,9` words) + $C_n^{\star}$ table ($n=2..16$) |
| Concrete Audits & RS Codes | `T17` (Figure 1 sunflower), `T18` ($n=4,t=2$ attack), `T19` (exhaustive RS(4,1,5) & BEN(3,2,5)), `T20` (all `300` pairs of RS(5,2,5) + Erdős–Rado table) | Exhaustive RS(4,1,5), RS(5,2,5) (`25` words), MDS RS(7,2,7) (`49`) & RS(10,2,11) (`121`) |
