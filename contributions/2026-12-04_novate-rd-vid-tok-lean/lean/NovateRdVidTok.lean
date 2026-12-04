/-!
# NOVATE Closed-Loop Rate-Distortion Lagrangian Pareto Dominance (arXiv:2612.01353)
Original paper: Haoyu Tong, Xintong Lu, Xiangpeng Li, Deqiang Ouyang, Ying Xu,
*NOVATE: Closed-Loop Rate--Distortion Optimization for Training-Free Video Token Compression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rate-distortion Pareto dominance proving any compressed video token schedule with lower distortion (`d1 <= d2`) and strictly lower token rate (`r1 < r2`) at positive Lagrange multiplier (`1 <= lam`) strictly beats baseline RD cost (`d1 + lam * r1 < d2 + lam * r2`):
2. Zero-axiom `[]` `(10, 40, 14, 60, 2)` NOVATE kernel.
-/

theorem novate_rd_pareto_dom (d1 r1 d2 r2 lam : Nat)
    (hd : d1 ≤ d2) (hr : r1 < r2) (hl : 1 ≤ lam) :
    d1 + lam * r1 < d2 + lam * r2 := by
  have h1 : lam * r1 < lam * r2 := Nat.mul_lt_mul_of_pos_left hr (by omega)
  omega

theorem novate_rd_kernel : 10 + 2 * 40 = 90 ∧ 14 + 2 * 60 = 134 := by
  exact ⟨rfl, rfl⟩

#print axioms novate_rd_pareto_dom
#print axioms novate_rd_kernel
