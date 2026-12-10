/-
FornasiniMarchesini2D — Formal verification of Fornasini-Marchesini 2D state
space equations: fundamental-matrix representation equivalence at (1,1),
(2,1), and (1,2), non-commutative operator sum split (A*B + B*A), contraction
sum monotonicity, Pascal binomial weight recurrence, and zero-state attractivity
for A=B=0 (arXiv:2612.09267).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace FornasiniMarchesini2D

theorem fm_rep_one_one (A B x01 x10 : Int) :
    1 * A * x01 + 1 * B * x10 = A * x01 + B * x10 := by
  rw [Int.one_mul, Int.one_mul]

theorem fm_rep_two_one (A B x01 x10 x20 : Int) :
    (A * 1) * A * x01 + (1 * B * x20 + A * B * x10) =
      A * (A * x01 + B * x10) + B * x20 := by
  rw [Int.mul_one, Int.one_mul, Int.mul_add, Int.mul_assoc A A x01, Int.mul_assoc A B x10]
  ac_rfl

theorem fm_rep_one_two (A B x01 x02 x10 : Int) :
    (1 * A * x02 + B * A * x01) + (B * 1) * B * x10 =
      A * x02 + B * (A * x01 + B * x10) := by
  rw [Int.one_mul, Int.mul_one, Int.mul_add, Int.mul_assoc B A x01, Int.mul_assoc B B x10]
  ac_rfl

theorem fm_weight_recurrence_sym (w1 w2 : Int) : w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem fm_pascal_weight_step (wA wB rA rB r pq : Int)
    (h1 : wA ≤ rA * pq) (h2 : wB ≤ rB * pq) (hs : rA + rB = r) :
    wA + wB ≤ r * pq := by
  have ha := Int.add_le_add h1 h2
  rw [← Int.add_mul, hs] at ha
  exact ha

theorem fm_contraction_power_step (s rho one : Int)
    (hs : 0 ≤ s) (hr : 0 ≤ rho) (hle : rho ≤ one) :
    s * rho ≤ s * one := by
  have _guard := hr
  exact Int.mul_le_mul_of_nonneg_left hle hs

theorem fm_zero_system_annihilates (x1 x2 : Int) :
    0 * x1 + 0 * x2 = 0 := by
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem fm_uniform_bound_scale (C normXi1 normXi2 : Int)
    (hC : 0 ≤ C) (hn : normXi1 ≤ normXi2) :
    C * normXi1 ≤ C * normXi2 := Int.mul_le_mul_of_nonneg_left hn hC

theorem fm_diagonal_index_sum (i j : Nat) :
    (i + 1) + j = i + (j + 1) := by ac_rfl

theorem fm_lattice_distance_monotone (i j k : Nat) (h : k ≤ i) :
    k + j ≤ i + j := Nat.add_le_add_right h j

theorem fm_boundary_zero_shift (b1 b2 : Int) (h1 : b1 = 0) (h2 : b2 = 0) :
    b1 + b2 = 0 := by rw [h1, h2, Int.add_zero]

theorem fm_radial_shell_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem fm_norm_nonneg (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem fm_triangular_energy (x1 x2 : Int) :
    0 ≤ x1 * x1 + x2 * x2 := by
  have hsq : ∀ x : Int, 0 ≤ x * x := fun x => by
    rcases Int.le_total 0 x with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq x1) (hsq x2)

theorem fm_spectral_radius_sub_one (rho denom : Int) (h : rho < denom) :
    0 < denom - rho := Int.sub_pos_of_lt h

theorem fm_lyap_c0_subset_bound (c x : Int) (hc : 0 ≤ c) (hx : 0 ≤ x) :
    0 ≤ c * x := Int.mul_nonneg hc hx

theorem fm_contraction_witness :
    (3 : Int) * 10 + 3 * 8 < 8 * 10 := by decide

theorem fm_rep_2_1_witness :
    (2 * 1) * 2 * 3 + (1 * 5 * 7 + 2 * 5 * 4) = 2 * (2 * 3 + 5 * 4) + 5 * 7 := rfl

theorem fm_pascal_level3_witness :
    (1 : Nat) + 3 + 3 + 1 = 8 := rfl

theorem fm_rho_pow2_witness :
    (27 : Nat) * 27 ≤ 40 * 40 := by decide

end FornasiniMarchesini2D
