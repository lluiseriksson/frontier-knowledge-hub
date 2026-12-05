# Cycle #513 — The Random Graph on Hall's Universal Group (`arXiv:2611.36370`)

- **Paper:** *The random graph on Hall's universal group* (`arXiv:2611.36370`)
- **Authors:** Rizos Sklinos (AMSS, Chinese Academy of Sciences), Shichang Song (Beijing Jiaotong University)
- **Target Constructions, Group Identities & Small-Cancellation Bounds Verified:**
  1. **Obstructions for Orders $m=2, 3$ (`Facts`, Sec. 3):**
     - Verified algebraic forcing for order-$2$ Cayley graphs (`x^2 = (gx^{-1})^2 = 1 \implies xgx = g^{-1} \implies (g^2 x^{-1})^2 = 1`) and exhaustive checks over $S_3, A_4, S_4$.
     - Verified order-$3$ Cayley identity $(g^j h)^3 = a_0^j a_1^j a_2^j$ (`a_i = h^i g h^{-i}`, `h^3 = 1`) and cancellation $(a_0^2 a_1^2 = (a_0 a_1)^2 \implies [a_0, a_1] = 1)$ forcing $(g^3 y^{-1})^3 = 1$, plus exhaustive search in finite group extensions ($A_4, S_4, \mathrm{SL}_2(\mathbb{F}_3)$).
  2. **$C'(1/6)$ Free-Product Small Cancellation Quotient (`Sec. 3`, $m \ge 7$):**
     - Implemented exact free-product normal form, weak/cyclic reduction, and full symmetrization $\overline{R}$ over $P = (F \times \langle c \rangle \times \langle d \rangle) * \langle t \rangle$ with $w = d t (d^2 t)^3$ (`|aw| = 8` syllables).
     - Exhaustively generated all cyclic permutations, inverses, and conjugates in $\overline{R}$ across finite groups $F \in \{C_2, C_2 \times C_2, S_3\}$ for $m \in \{7, 8, 9\}$ and prime $q > m$, computing exact maximum piece syllable length **$9 < 8m/6$** and Greendlinger half-length bound $8(m/\ell) \le 4m = L/2$ for $(u^{-1}w)^{m/\ell}$.
  3. **Uniform Subgroup Definability (`UniformDef`) & Direct-Product Coding (`Sec. 4`):**
     - Exhaustively verified $b \in \langle a_1, \dots, a_n \rangle \iff C_G(C_G(\bar a)) = \langle \bar a \rangle$ inside ambient extensions over finite groups $S_3, D_4, A_4, S_4$, and verified injectivity & arithmetic coding `(a, b) \mapsto a b^g` inside $F \times F$.

## Source Inspection
- Audited `mainv2.tex` (`1,130` lines): noted minor formatting detail on line 504 (`$Cay(\Ha, \Ha_7)$` italic instead of `\Cay`) and trailing old affiliation draft lines 1111–1130 after `\end{document}`.

## Verification Artifacts
- Pure-stdlib free-product normal-form & $C'(1/6)$ piece verifier, finite group obstruction & double-centralizer verifier: [verify_hall_group_random_cayley.py](verify_hall_group_random_cayley.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [HallGroupRandomCayley.lean](HallGroupRandomCayley.lean)
