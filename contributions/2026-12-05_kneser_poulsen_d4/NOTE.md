# NOTE — arXiv:2612.00056: *The Kneser--Poulsen volume inequalities for $d+4$ balls* (Peiwei Wu & Qian Peng, Univ. of Melbourne, 28 Nov 2026)

## Why This Paper Matters
Resolves **Open Problem 13 of Bezdek and Langi** for ALL dimensions $d \ge 3$ and ALL $N \le d + 4$ balls of arbitrary radii: every pairwise non-contractive rearrangement satisfies both $U_d(p,r) \le U_d(q,r)$ and $I_d(p,r) \ge I_d(q,r)$.

Key algebraic & geometric mechanisms independently audited in pure zero-float Python and constructive Lean 4.36.0:
1. **4-Dimensional Lift ($D = d + 4$) & Second-Difference Volume Recovery:** Unlike Bezdek–Connelly ($D = d + 2$ for $N \le d+3$), Gram interpolation of $N = d+4$ points requires $N - 1 = d + 3$ dimensions; lifting to $D = d + 4$ places a 4D normal fiber above each $x \in \mathbb{R}^d$ with section volume $\frac{\pi^2}{2}(M_b(x)+\sigma)_+^2$, recovered via $h^{-2}\Delta_h^2 (u)_+^2 \in [0, 2]$ (identically $2$ on $u \ge 0$).
2. **Exact Wedge Convexity Algebraic Core (`Lemma lem:wedge`):** Every power wall $W_K$ in dimension $m = D - 1 = d + 3$ has at most $N - 2 \le m - 1$ constraints, slicing down to 3D with $\le 2$ planes. We verified the exact polynomial identities $(bc - a)^2 = (a^2 + b^2 - 2abc) - b^2(1-c^2) \implies T(\beta) \ge \max(a^2,b^2)$ and $(\rho^2-a^2)(\rho^2-b^2) - (\rho^2 c - ab)^2 = \rho^2(1-c^2)(\rho^2 - T(\beta))$ universally over $\mathbb{Z}$ and over 500 rational tuples.
3. **Sharpness Counterexample ($m$ Constraints):** For $K = P \times \mathbb{R} \subset \mathbb{R}^m$ ($m$ half-spaces), $\sqrt{s+2h} + \sqrt{s} < 2\sqrt{s+h}$ follows strictly from $(s+h)^2 - s(s+2h) = h^2 > 0$.

## Verified Files in This Contribution
- `verify_kneser_poulsen_d4.py` -> pure-stdlib zero-float verifier (`cert_kneser_poulsen_d4.json`)
- `KneserPoulsenDPlus4.lean` -> 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
