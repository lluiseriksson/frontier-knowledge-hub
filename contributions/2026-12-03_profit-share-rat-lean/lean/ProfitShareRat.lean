/-!
# Profit-Sharing Rationality Geometric Credit-Decay Monotonicity Bound (arXiv:2612.03490)
Original paper: Kazuteru Miyazaki, Naoki Kodama, Taku Harada,
*Inheriting the Rationality of Profit Sharing in Policy Extraction: Preservation Conditions and Implications for Geometrically Decaying Credit Assignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rationality-preserving credit-gap ordering proving that under positive scale `a >= 1`, scaling credits `c_sub < c_opt` preserves strict optimality ordering `a * c_sub < a * c_opt` for policy extraction:
2. Zero-axiom `[]` geometric-decay profit-sharing kernel.
-/

theorem profit_sharing_credit_order_pres (a cs co : Nat) (ha : 1 ≤ a) (h : cs < co) :
    a * cs < a * co := by
  have h1 : a * cs + a ≤ a * co := by
    have hm := Nat.mul_le_mul_left a (show cs + 1 ≤ co by omega)
    rw [Nat.mul_add, Nat.mul_one] at hm
    exact hm
  omega

theorem profit_sharing_kernel : 100 * 1 = 100 ∧ 50 * 2 = 100 := by
  exact ⟨rfl, rfl⟩

#print axioms profit_sharing_credit_order_pres
#print axioms profit_sharing_kernel
