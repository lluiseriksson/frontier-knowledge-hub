# Sweep #3785 — Constructive Lean 4 Formalization & Sharpened $C_n^{\star}$ Constant for Chen's Sunflower Proof of the Blackburn–Etzion–Ng Traceability Conjecture (`arXiv:2612.06173`)

- **Date:** 2026-12-04
- **Paper:** Hong-Bin Chen, *Asymptotically Tight Bound for Traceability Codes of General Strength*, `arXiv:2612.06173` (`math.CO`)
- **Contribution:** [#3684 — `contributions/2026-12-04_traceability_sunflower_bound/NOTE.md`](../contributions/2026-12-04_traceability_sunflower_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3808` | **Lemma ID:** `LEM-2026-12-04-333315651`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`153 ms`, SHA-256 `06661809b4a42e924f01210f7ed8afd0ad3f5d156f1fa438904f83a38ef43e6e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5.66 s`).

## Key Contributions
1. **Constructive Lean 4 Formalization of All Pillars of Theorem 1 (`T1`–`T12`):** Certifies ceiling/MDS traceability gaps $t(s-1) < \lceil n/t \rceil$, Section 3 coalition budget $n - K \le t(t-1)s$, disjoint-petal pigeonhole margin $m-1 = (t-1)k+1 > (j-1)k$, Erdős–Rado recurrence, zero-float power-of-two bound $(2Q)^s > q^s$, universal MDS traceability (`T9`), both $K=n$ and $K<n$ refutations (`T10`–`T11`), and Lemma 2 bad-word pigeonhole (`T12`) with `0 Classical.choice`.
2. **Sharpened Length-Only Constant $C_n^{\star} \ll C_n$ (`T7`, `T14`–`T16`):** Proves $\lceil n/t^2 \rceil = 1$ for all $t \ge \max(2, \lceil \sqrt{n} \rceil)$, replacing Chen's $\max_{2 \le t \le n} c(n,t)$ by $C_n^{\star} = \max_{2 \le t \le \max(2, \lceil \sqrt{n} \rceil)} c(n,t)$ — a `125/8 = 15.625x` improvement at $n=4$ (`1,536` vs `24,000`), `83521/6561` (`12.73x`) at $n=5$, and **`> 15,845x`** at $n=10$.
3. **Universal All-Odd-$q$ Proof of Optimal Length-3 BEN Code (`T13`) & End-to-End Constructive Audits (`T17`–`T20`):** Proves $2$-traceability of the $3(q-1)/2$ 3-group code universally for every $r \ge 1$; executes constructive Erdős–Rado (`60` trials), `5` disjoint-petal attacks (`K=n` & `K<n`), Figure 1 audit, and exhaustive RS(4,1,5), RS(5,2,5) (`300` pairs), and BEN($q=3,5,7$) certifications.
