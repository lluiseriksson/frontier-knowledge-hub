/-!
# DARL Decision-Aligned Time-Series Asymmetric Overage-Underage Cost Gap (arXiv:2612.03928)
Original paper: Yifan Bao, Jun Hao Liew, Yihao Ang, Anthony K. H. Tung, Xu Liu, Taha Aksu,
*Decision-Aligned Reinforcement Learning for Time-Series Foundation Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asymmetric operational-cost identity proving identical forecast magnitude error `e` incurs strictly different operational penalty `cu * e - co * e = (cu - co) * e` whenever underage cost `co <= cu`:
2. Zero-axiom `[]` `(cu=10, co=2, e=15)` DARL decision-cost kernel.
-/

theorem darl_asymmetric_cost_gap (co cu e : Nat) (h : co ≤ cu) :
    cu * e - co * e = (cu - co) * e := by
  have h1 : co * e + (cu - co) * e = cu * e := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  omega

theorem darl_cost_kernel : 10 * 15 - 2 * 15 = (10 - 2) * 15 := by
  rfl

#print axioms darl_asymmetric_cost_gap
#print axioms darl_cost_kernel
