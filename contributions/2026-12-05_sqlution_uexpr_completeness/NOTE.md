# Bound to Be Complete: SQL Equivalence Verification via U-Expressions (`arXiv:2611.28516`)

- **Paper:** Haoran Ding, Zhaoguo Wang, Zuming Jiang, Haibo Chen, Jinyang Li, and Ruzica Piskac, *Bound to be Complete: Efficient Verification for SQL Equivalence via U-Expressions* (`arXiv:2611.28516`).
- **Source inspected:** `main.tex` (`1-1180`)
- **Core Algorithmic & Verification Advances (`SQLution`):**
  1. **Functional U-Expression Multiplicity Semantics (`Section 3`, `tab:uexpr-terms`):**
     Models each SQL query as an integer-valued multiplicity function $f:\mathrm{Tuple}\to\mathbb N$ using relation multiplicities $\llbracket R\rrbracket(t)$, Boolean brackets $[b]\in\{0,1\}$, bounded/unbounded summations $\sum_t e(t)$, selection $f_l(t)\cdot[p(t)]$, projection $\sum_{t_l} f_l(t_l)[t=t_l.a]$, and bag union $f_l(t)+f_r(t)$, avoiding tuple-permutation enumeration and shrinking motivating-example formulas from `179` AST nodes (`78` vars) down to `26` AST nodes (`15` vars).
  2. **Order Semantics Encoding & Rank Rewrite (`Section 4.1–4.2`, `fig:preprocess`):**
     - Eliminates `LIMIT m OFFSET n` via unique-key self-join rank counts $s(t_1) = \sum_{t_2} [t_1.\mathrm{attr} \prec t_2.\mathrm{attr}]$ filtered to $n \le s < m+n$ (`m` selected rows starting after `n`).
     - Handles all three `ORDER BY` combinations completely: (1) both unordered ($\exists t.\ f_1(t)\neq f_2(t)$), (2) mixed ($\exists t_1\neq t_2.\ f_2(t_1)>0\land f_2(t_2)>0$ catches non-singleton ambiguity; otherwise unordered check suffices), (3) both ordered (bag check + explicit order-reversal check on $(t_1,t_2)$).
  3. **Complete Bounded-Expansion Decision Procedure & Spider Evaluation (`Section 1, 3`):**
     Under bounded table cardinality $b$, only finitely many distinct tuples can give $e(t) > 0$, expanding every $\sum_t e(t)$ to a sound/complete finite sum; across `997` Spider query pairs, `SQLution` supports all `997` (`271` non-equivalent) vs `Polygon`'s `716` (`162` non-equivalent), cutting time by `>50%` on `92.9%` of mutual counterexamples (up to `98.6%`, `802 ms -> 11 ms`).
- **Artifacts:**
  - Exact relational-bag & `LIMIT`/`OFFSET` rank verifier: `verify_sqlution_uexpr_completeness.py`
  - Zero-axiom Lean 4 formalization: `SqlutionUexprCompleteness.lean`
