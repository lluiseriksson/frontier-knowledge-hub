# Linear Growth Conjecture for del Pezzo Fibrations in Char $p$ (`arXiv:2612.11080`)

- **Paper:** *On the linear growth conjecture for del Pezzo fibrations* — Sho Tanimoto (`math.AG`, `math.NT`).
- **Core results verified:**
  1. **Approximation of the linear growth conjecture over $\mathbb F_q(B)$ (`Theorem 1.1`, `Theorem 1.2`):** For smooth cubic ($d=3$) and quartic ($d=4$) del Pezzo surfaces over global function fields $K = \mathbb F_q(B)$ of characteristic $p \ge 11$ (and general $d \ge 1$ admitting a Gorenstein terminal del Pezzo fibration model $\pi : \mathcal X_{\overline k} \to B_{\overline k}$), removing the union $V$ of $(-K_X)$-lines yields $N(\mathbb F_q, X \setminus V, h) = o(q^{h(1+\epsilon)})$ whenever $q^\epsilon > C_{X_{\overline k}}$ and $p > R_d$.
  2. **Picard lattice & exact $(-1)$-curve line enumeration (`d = 1..8`):** For smooth degree-$d$ del Pezzo surfaces $X = \mathrm{Bl}_r \mathbb P^2$ ($r = 9 - d$), verified the Lorentzian intersection pairing on $\mathrm{Pic}(X) \cong \mathbb Z H \oplus \bigoplus_{i=1}^r \mathbb Z E_i$ ($H^2 = 1, E_i^2 = -1$), canonical degree $K_X^2 = 9 - r = d$, and exact enumeration of all $(-1)$-curves ($L^2 = -1, L \cdot K_X = -1$) matching classical counts: $27$ ($d=3$), $16$ ($d=4$), $10$ ($d=5$), $6$ ($d=6$), $3$ ($d=7$), $1$ ($d=8$).
  3. **Orthogonal root system $E_{9-d}$ & geometric Manin invariants (`Section 1.2.3`):** Verified $K_X^\perp$ Weyl root counts ($72$ in $E_6$ for $d=3$; $40$ in $D_5$ for $d=4$; $20$ in $A_4$ for $d=5$; $8$ in $A_2+A_1$ for $d=6$) and integer-exponent height counting bounds $q^{h(1+\epsilon)}$ across $p \ge 11$.
- **Artifacts:**
  - Exact Picard lattice, $(-1)$-line & root-lattice verifier: [verify_del_pezzo_linear_growth_charp.py](./verify_del_pezzo_linear_growth_charp.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [DelPezzoLinearGrowthCharP.lean](./lean/DelPezzoLinearGrowthCharP.lean)
