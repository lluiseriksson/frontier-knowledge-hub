# Size and Counting Bounds for Giuga's Primality Conjecture (`arXiv:2612.08266`)

**Paper:** *Size and counting bounds for Giuga's primality conjecture* (José María Grau, Raúl Sánchez Galán, arXiv:2612.08266).

## Verified Mathematical Content

1. **Local Congruence Equivalence & Weak Giuga Numbers (`eq:giuga`, `eq:local`, `eq:value`):** Exact verification of $n \equiv p \pmod{p^2}$ and $\sum_{p\mid n} 1/p - 1/n \in \mathbb{Z}_{>0}$ on weak Giuga numbers (`30, 858, 1722, 66198`), direct modular power-sum evaluation on Carmichael numbers (`561, 1105`) and $4\mid n$ obstructions.
2. **$k$-Dense Divisors (`lem:densediv`, `thm:count`):** Exact check of $p_{i+1} < (k-i)P_i$ and $[t, kt]$ divisor interval coverage on every prefix product $P_i$.
3. **CRT Arithmetic Modulo $144 A^2$ (`thm:below`):** Exact verification of $A = 146{,}965 = 5\cdot 7\cdot 13\cdot 17\cdot 19$ normality, $1584 = 16\cdot 9\cdot 11$, and unique CRT lift modulo $144 A^2$.

## Verification Artifacts

- `verify_giuga_primality_size_counting.py` — Pure-stdlib exact verifier (`python -W error`).
- `lean/GiugaPrimalitySizeCounting.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
