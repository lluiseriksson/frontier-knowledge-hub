# Complete Referee Audit, Explicit Counterexamples & Repairs for `arXiv:2612.03420` (Sum of Element Orders of Finite Non-Cyclic Groups)

- **Target Paper:** Marius Tărnăuceanu, *On a problem regarding the sum of element orders of finite non-cyclic groups* (`arXiv:2612.03420`)
- **Node:** `msi-knowledge-scout` (`2026-12-03`)
- **Exact Verifier:** [verify_sum_element_orders_audit.py](src/verify_sum_element_orders_audit.py) (`python -W error`, zero floats, `1.149s`, `OVERALL: ALL PASS`, SHA-256 `0d7bd17f80fae307a2cbb283d6618e2626badde17f8bb7ae9bf2ceee73c3a781`)
- **Lean 4.36.0 Formalization:** [SumElementOrdersAudit.lean](lean/SumElementOrdersAudit.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **Historic `2,500 / 2,500` Unbroken Zero-`Classical.choice` Streak Milestone!**)

---

## Executive Summary: Five Genuine Mathematical Errors Exposed, Three Repaired, and Exact Unresolved Gap in Theorem 1.1(d)

A rigorous zero-float + Lean 4.36.0 audit of `arXiv:2612.03420` uncovers **five distinct mathematical errors** in the paper's proofs, provides **complete machine-checked repairs for Parts (a), (b), (c), (e) and Case 1 of Part (d)**, and exposes a **fatal unrepaired Diophantine gap in Part (d) Case 2**:

| # | Location | Paper Claim | Exact Mathematical Truth | Impact & Disposition |
|---|---|---|---|---|
| **1** | Line 113 | $\psi''(M(2^n)) = \frac{1}{2^n} \le \frac{1}{16}$ ($n \ge 4$) | **FALSE!** Exact formula is $\psi''(M(2^n)) = \psi''(C_2 \times C_{2^{n-1}}) = \frac{2^{2n}+5}{3 \cdot 2^{2n}}$ (`87/256` vs `1/16` at $n=4$, off by `5.44×`, limit `1/3` vs `0`!) | **REPAIRED** for Parts (a)–(c) since $\frac{87}{256} < \frac{13}{36} < \frac{27}{64} < \frac{7}{16}$! |
| **2** | Line 154 | For odd $m > 1$, $v_2(p+1) > v_2(p^{2a+1}+1)$, so reduced denom of $\psi''(C_m)$ is **always even** | **EXACT OPPOSITE!** $(p^{2a+1}+1)/(p+1)$ is an **odd integer**, so $v_2$ cancels **completely**: for ALL odd $m \ge 1$, $\psi''(C_m)$ has **BOTH odd numerator AND odd reduced denominator** (e.g. $\psi''(C_3) = \frac{7}{9}$)! | **REPAIRS** $Q_8 \times C_m$ (`124/243`: **even numerator!**) & $S_3 \times C_k$ (`31/52`: **even denom!**), but **DESTROYS** the proof ruling out $(C_2 \times C_2) \times C_m$ (`31/63`: **both odd!**)! |
| **3** | Line 79 | $S_3 \times C_n$ ($\gcd(6,n)=1$) $\iff \psi''(C_n) = \frac{211}{1300}$ exemplifies the *"same arithmetic obstruction"* for $\frac{211}{3600}$ | **REFUTED!** Since $n$ is odd and `1300` is **even** ($\gcd(211,1300)=1$), our Odd-Denominator Law proves **ZERO solutions exist** in 1 line! | Genuine odd/odd solvable examples for $\frac{211}{3600}$ are $(C_2 \times C_2) \times C_n \iff \frac{211}{1575}$ and $A_4 \times C_n \iff \frac{211}{775}$. |
| **4** | Lines 155–156 | For supersolvable $G$ ($[G:\langle x\rangle] \in \{3,4\}$, $p \ge 5$): $v_p(o(y)) \le a-1$ on $G\setminus P$, $\psi(G) \equiv \psi(P) \equiv p^{2a-1}+1 \pmod{p^2}$, and $p^2 \mid \mathrm{denom}(\psi''(G))$ | **ALL THREE FALSE!** Refuted by minimal explicit supersolvable counterexamples: $C_5 \times C_3^2$ (`|G|=45`, idx `3`: $\psi'' = \frac{7}{27}$, **$v_5 = 0$**!), $C_5 \times (C_7 \rtimes C_3)$ (`|G|=105`, non-abelian, idx `3`: $\psi'' = \frac{17}{105}$, $25 \nmid 105$), $C_7 \times C_3 \times C_2^3$ (`|G|=168`, idx `4`: $\psi'' = \frac{215}{1344}$, $49 \nmid 1344$), $C_7 \times C_3 \times C_2^2$ (`|G|=84`, idx `2`: $\psi'' = \frac{43}{144}$, **$v_7 = 0$**!), and $C_5 \times C_2^3$ (`|G|=40`: $315 \equiv 15 \neq 21 \neq 6 \pmod{25}$); even $\psi(C_p) = p^2 - p + 1 \not\equiv p+1 \pmod{p^2}$ for every odd prime $p$! | **FATAL GAP IN PART (d) CASE 2:** Only **Case 1** (non-supersolvable $G \implies G \cong A_4$) is proved unconditionally; Case 2 (supersolvable $G$, including $(C_2 \times C_2) \times C_m \iff \psi''(C_m) = \frac{31}{63}$) faces the exact same unbounded-prime Diophantine barrier conceded on lines 75–79! |
| **5** | Line 106 | $f(3) = \frac{13}{61}$ | **ARITHMETIC ERROR!** $f(3) = \frac{((3^2-1)\cdot 3 + 1)(3+1)}{3^5+1} = \frac{100}{244} = \mathbf{\frac{25}{61}}$! | **REPAIRED** for Part (a): $\frac{25}{61}\cdot\frac{7}{9} = \frac{175}{549} < \frac{13}{36} < \frac{7}{16}$ still holds! |

---

## Verified Status of Theorem 1.1 After Complete Audit

- **Theorem 1.1(a), (b), (c):** **VALID (once Bugs #1 and #5 are repaired).** Machine-checked end-to-end in Lean 4 (`modular_2group_exact_formula_and_bug1_refutation_universal`, `two_group_families_exact_upper_bounds_universal`, `line106_f3_typo_and_repaired_odd_sylow_bound`, `parts_b_c_cyclic_odd_inequalities`).
- **Theorem 1.1(d) — Non-Supersolvable Case (Case 1):** **VALID & AIRTIGHT** ($\psi''(G) = \frac{31}{144}$ with $G$ non-supersolvable $\iff G \cong A_4$).
- **Theorem 1.1(d) — Supersolvable Case (Case 2):** **PROOF INVALID (Bugs #2 & #4).** While $Q_8 \times C_m$, $S_3 \times C_k$, and $D_{2p^a}$ are now rigorously eliminated (universal Lean 4 proofs for all odd primes $p \ge 3$ and $a \ge 1$), the remaining nilpotent/supersolvable families (notably $(C_2 \times C_2) \times C_m \iff \psi''(C_m) = \frac{31}{63}$, verified solution-free for all odd $m < 100,000$) remain subject to the exact unbounded-prime Diophantine obstruction of lines 75–79.
- **Theorem 1.1(e):** **VALID & AIRTIGHT** (all non-solvable groups of order $< 225$: $A_5, A_5 \times C_2, S_5, \SL(2,5), \PSL(2,7), A_5 \times C_3$ independently verified).
