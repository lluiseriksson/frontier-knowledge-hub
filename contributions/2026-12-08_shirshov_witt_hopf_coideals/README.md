# 2612.08758 — A Generalization of the Shirshov–Witt Theorem

- **Paper:** B.-F. Yu and G.-S. Zhou, *A generalization of the Shirshov–Witt theorem*, `arXiv:2612.08758`
- **Core Results Formalized & Verified:**
  1. **Theorem A (`thm:intro-free`)**: Every one-sided coideal subalgebra of a free connected graded Hopf algebra is free as a graded algebra, combining Cohn's weak algorithm criterion (`thm:Cohn-criterion`) on weak bases $F_n R / D_n$ ($D_n = F_{n-1} R + \sum_{i+j=n} F_i R F_j R$), Hilbert series $H_R(t) = (1 - H_{Q(R)}(t))^{-1}$, and relative Lyndon PBW filtrations (`NSym`, `SSym`, `WQSym`, `SQSym`, `PQSym`).
  2. **Non-weak filtration obstruction (`rem:filtration`)**: Explicit verification that $\mathbb{k}[x]$ equipped with $F_n R = \operatorname{span}\{1,\dots,x^{2n}\}$ has weak basis $(x, x^2)$ failing freeness ($x^2 = x \cdot x$).
  3. **Lyndon–Witt combinatorics & tensor coalgebra (`thm:intro-cofree`)**: Exact Chen–Fox–Lyndon word factorization, Witt's necklace counting identity, deconcatenation/shuffle Hopf compatibility, and Theorem B dual multibrace recursion $W(U)_n$ with unit axioms `eq:Map-M` ($M_{1,0}=M_{0,1}=\mathrm{id}$, $M_{0,0}=M_{p,0}=M_{0,p}=0$ for $p>1$).
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_shirshov_witt_hopf_coideals.py` -> zero-float exact rational checks (`Fraction`), outputting `OVERALL: ALL PASS`.
  - `lean lean/ShirshovWittHopfCoideals.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
