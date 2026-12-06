# On Solvability of $\mathrm{HH}^1$ of Odd $p$-Groups (Antrobus, `arXiv:2512.14555`)

- **Cycle:** `955`
- **Date:** `2026-12-06`
- **Paper:** *On solvability of $\mathrm{HH}^1$ of odd $p$-groups* (`SolubilityOfpGroups.tex`)
- **Author:** Matthew Antrobus
- **ArXiv:** `2512.14555` (`math.KT`, `math.RA`, `math.RT`)
- **Primary Lemma:** `antrobus_hh1_solvability_odd_p_groups`
- **Verification:** `OVH Python (verify_antrobus_hh1_solvability_odd_p_groups.py, -W error) + Lean 4.36.0 (AntrobusHh1SolvabilityOddPGroups.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Acyclicity Characterization (`Theorem 1`):**
   Let $P$ be a finite $p$-group for an odd prime $p \ne 2$ and let $k$ be a field of characteristic $p$. Define the directed graph $\Gamma(P)$ with vertex set $P/\Phi(P) \setminus \{1\}$ (equivalently minimal generating directions) having a directed edge $a \to b$ iff there exist lifts $x \mapsto a$, $y \mapsto b$ such that the relative group-algebra/group trace satisfies $\mathrm{tr}^P_{C_P(x)}(y) \notin \Phi(C_P(x)/C_P(x)')$. Then $\mathrm{HH}^1(kP)$ is solvable as a Lie algebra if and only if $\Gamma(P)$ is acyclic.
2. **$n$-Strong Solvability Length Bound (`Corollary 1`):**
   For odd $p$, $\mathrm{HH}^1(kP)$ is $n$-strongly solvable iff the longest directed path length $l(\Gamma(P))$ satisfies $l(\Gamma(P)) < n + 1$.
3. **Direct Product Preservation (`Corollary 2`, Odd-Prime Exclusivity):**
   For odd $p$, $\mathrm{HH}^1(k(P_1 \times P_2))$ is solvable iff both $\mathrm{HH}^1(kP_1)$ and $\mathrm{HH}^1(kP_2)$ are solvable, contrasting with $p = 2$ where $C_2 \times C_2$ exhibits non-solvability phenomena.
