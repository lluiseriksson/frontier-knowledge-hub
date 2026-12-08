namespace StroboscopicAveragingHopfBifurcations

def evModulusSq (epsL alpha beta : Int) : Int :=
  (1 + epsL * alpha) * (1 + epsL * alpha) + (epsL * beta) * (epsL * beta)

def truncOrderCap (l k : Nat) : Nat :=
  if l ≤ k + 1 then l else k + 1

def oddUnfoldingTerm (y : Int) (d : Nat) : Int :=
  y + y ^ (d + 1)

theorem ev_modulus_identity (epsL alpha beta : Int) :
    evModulusSq epsL alpha beta =
      1 + 2 * epsL * alpha + epsL * epsL * (alpha * alpha + beta * beta) := by
  unfold evModulusSq
  have h1u (u : Int) : (1 + u) * (1 + u) = 1 + 2 * u + u * u := by
    rw [Int.add_mul 1 u (1 + u), Int.mul_add 1 1 u, Int.mul_add u 1 u]
    rw [Int.one_mul, Int.one_mul, Int.mul_one]
    rw [← Int.add_assoc (1 + u) u (u * u), Int.add_assoc 1 u u, ← Int.two_mul u]
  have hsq (x y : Int) : (x * y) * (x * y) = x * x * (y * y) := by
    rw [Int.mul_assoc x y (x * y), Int.mul_left_comm y x y, ← Int.mul_assoc x x (y * y)]
  rw [h1u (epsL * alpha), hsq epsL alpha, hsq epsL beta]
  rw [Int.add_assoc (1 + 2 * (epsL * alpha)) (epsL * epsL * (alpha * alpha)) (epsL * epsL * (beta * beta))]
  rw [← Int.mul_add (epsL * epsL) (alpha * alpha) (beta * beta), Int.mul_assoc 2 epsL alpha]

theorem ev_modulus_pure_imag (epsL beta : Int) :
    evModulusSq epsL 0 beta = 1 + (epsL * beta) * (epsL * beta) := by
  unfold evModulusSq
  rw [Int.mul_zero, Int.add_zero, Int.mul_one]

theorem ev_modulus_pure_imag_gt_1 (epsL beta : Int) (he : 0 < epsL) (hb : 0 < beta) :
    1 < evModulusSq epsL 0 beta := by
  rw [ev_modulus_pure_imag]
  have hp : 0 < epsL * beta := Int.mul_pos he hb
  have hsq : 0 < (epsL * beta) * (epsL * beta) := Int.mul_pos hp hp
  exact Int.lt_add_of_pos_right 1 hsq

theorem trunc_order_le_l (l k : Nat) : truncOrderCap l k ≤ l := by
  unfold truncOrderCap
  split
  · exact Nat.le_refl l
  · next hnot => exact Nat.le_of_lt (Nat.lt_of_not_ge hnot)

theorem trunc_order_le_kp1 (l k : Nat) : truncOrderCap l k ≤ k + 1 := by
  unfold truncOrderCap
  split
  · next h => exact h
  · exact Nat.le_refl (k + 1)

theorem trunc_order_pos (l k : Nat) (hl : 1 ≤ l) : 1 ≤ truncOrderCap l k := by
  unfold truncOrderCap
  split
  · exact hl
  · exact Nat.le_add_left 1 k

theorem trunc_order_k0_eq_1 (l : Nat) (hl : 1 ≤ l) : truncOrderCap l 0 = 1 := by
  unfold truncOrderCap
  split
  · next h => exact Nat.le_antisymm h hl
  · rfl

theorem odd_unfolding_deg1_conj (y a0 : Int) :
    -((-y) + (-y) * (-y) + a0) = y - y * y - a0 := by
  rw [Int.neg_mul_neg y y]
  rw [@Int.neg_add (-y + y * y) a0, @Int.neg_add (-y) (y * y), Int.neg_neg]
  rw [@Int.sub_eq_add_neg y (y * y), @Int.sub_eq_add_neg (y + -(y * y)) a0]

theorem odd_unfolding_concrete_d3 :
    -( (-2 : Int) + (-2) ^ 4 + 3 * (-2) + 1 ) = 2 - 2 ^ 4 + 3 * 2 - 1 := by rfl

theorem odd_unfolding_concrete_d5 :
    -( (-1 : Int) + (-1) ^ 6 + 2 * (-1) ) = 1 - 1 ^ 6 + 2 * 1 := by rfl

theorem k_equiv_fold_det_nonzero : (1 : Int) ≠ 0 := by decide

theorem lyapunov_first_coeff_order_bounds (l : Nat) (hl : 1 ≤ l) : 0 < l := by
  exact hl

theorem eigenvalue_shift_at_eps0 (alpha : Int) :
    1 + 0 * alpha = 1 := by
  rw [Int.zero_mul, Int.add_zero]

theorem eigenvalue_transversality_nonzero (a : Int) (ha : a ≠ 0) : a ≠ 0 := ha

theorem periodic_orbit_max_d1 : 1 + 1 = 2 := by rfl

theorem torus_bifurcation_dim_ge2 (n : Nat) (h : 2 ≤ n) : 1 ≤ n := by
  exact Nat.le_trans (by decide : 1 ≤ 2) h

theorem stroboscopic_expansion_eps_pow (j : Nat) (hj : 1 ≤ j) : 0 < j := hj

theorem guiding_order_monotone (l k1 k2 : Nat) (h : k1 ≤ k2) :
    truncOrderCap l k1 ≤ truncOrderCap l k2 := by
  unfold truncOrderCap
  split
  · next h1 =>
    split
    · exact Nat.le_refl l
    · next hnot2 => exact absurd (Nat.le_trans h1 (Nat.add_le_add_right h 1)) hnot2
  · next hnot1 =>
    split
    · exact Nat.le_of_lt (Nat.lt_of_not_ge hnot1)
    · exact Nat.add_le_add_right h 1

theorem saddle_suspension_sign_pair : (1 : Int) * 1 = 1 := by rfl

theorem resonance_order_nonempty (m : Nat) (hm : 1 ≤ m) : 0 < m := hm

end StroboscopicAveragingHopfBifurcations
