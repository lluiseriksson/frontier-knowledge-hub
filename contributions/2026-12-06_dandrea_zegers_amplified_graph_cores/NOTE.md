# Cycle #1015 - D'Andrea-Zegers (arXiv:2510.16430): Amplified Graph C*-Algebras as AF Cores of Cuntz-Krieger Algebras

- **Source:** arXiv:2510.16430 (*On amplified graph C*-algebras as cores of Cuntz-Krieger algebras*, Francesco D'Andrea & Sophie Emma Zegers).
- **Topic:** Proof that for any finite directed acyclic graph $R$, the amplified graph C*-algebra $C^*(F_R)$ is isomorphic to the gauge-invariant AF core $C^*(E_R)^{U(1)}$ of the Cuntz-Krieger graph $E_R = R \cup \Delta$, proved via exact classification of their ordered dimension groups $(K_0, K_0^+, [1])$ and applied to quantum projective spaces $\mathbb{C} P^{n-1}_q$, quantum teardrops $\mathbb{W} P^1_q(1, r)$, and $Gr_q(2, 4)$.
- **Key Verified Facts:**
  - Exact integer matrix verification on finite DAGs ($L_5$, $L_7$, quantum lens/teardrops, and $Gr_q(2, 4)$ Bruhat poset): nilpotency $\widetilde{\Gamma}^n = 0$, exact inverse $\Gamma^{-1} = (I + \widetilde{\Gamma})^{-1} = \sum_{k=0}^{n-1} (-\widetilde{\Gamma})^k$, and exponential path bound $(\Gamma^k)_{v,w} \ge k$ for all $(v, w) \in R$.
  - Positive cone classification $K_0^+ = \{ x \in \mathbb{Z}^V \mid k_v > 0 \;\forall v \in \operatorname{Supp}(x)_{\min} \}$ verified alongside the obstruction $[1] - k[P_n] \in K_0^+$ distinguishing quantum $\mathbb{C} P^{n-1}_q$ from classical $\mathbb{C} P^{n-1}$.
  - 20 Lean 4 theorems verify DAG path depths, matrix inversion bounds, and minimal support dimension-group inequalities in pure constructive `Nat`.
