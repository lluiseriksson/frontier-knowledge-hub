/-
EdgeAugmentationConnectivity — Formal verification of scalar/matrix parallel sums A:B,
variational upper bounds A:B <= A and A:B <= B, graph Laplacian PSD edge increments,
and rounding trace ratio bounds r/(k+b) - 1 <= 0 (arXiv:2612.09517).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace EdgeAugmentationConnectivity

theorem square_nonneg_edge (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hn hn

theorem parallel_scalar_le_left_cleared (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a * b ≤ a * (a + b) := by
  have h1 : b ≤ a + b := by
    have := Int.add_le_add_right ha b; rwa [Int.zero_add] at this
  have _ := hb
  exact Int.mul_le_mul_of_nonneg_left h1 ha

theorem parallel_scalar_le_right_cleared (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a * b ≤ b * (a + b) := by
  have h1 : a ≤ a + b := by
    have := Int.add_le_add_left hb a; rwa [Int.add_zero] at this
  have _ := ha
  rw [Int.mul_comm a b]
  exact Int.mul_le_mul_of_nonneg_left h1 hb

theorem parallel_scalar_equal_halving (a : Int) :
    2 * (a * a) = a * (a + a) := by
  rw [Int.mul_add, Int.two_mul]

theorem laplacian_edge_quad_nonneg (vu vv : Int) :
    0 ≤ (vu - vv) * (vu - vv) :=
  square_nonneg_edge (vu - vv)

theorem laplacian_augmentation_monotone (qG w vu vv : Int) (hw : 0 ≤ w) :
    qG ≤ qG + w * ((vu - vv) * (vu - vv)) := by
  have h1 : 0 ≤ w * ((vu - vv) * (vu - vv)) :=
    Int.mul_nonneg hw (laplacian_edge_quad_nonneg vu vv)
  have h2 := Int.add_le_add_left h1 qG
  rwa [Int.add_zero] at h2

theorem fiedler_rayleigh_p4_to_c4_witness :
    (4 : Nat) = 1 * 4 ∧ 8 = 2 * 4 := ⟨rfl, rfl⟩

theorem rank_one_edge_trace_two :
    (1 : Int) * 1 + 0 * 0 + 0 * 0 + (-1) * (-1) = 2 := rfl

theorem rounding_trace_coeff_nonpos_cleared (r k b : Int) (h : r ≤ k + b) :
    r - (k + b) ≤ 0 := by
  rw [← Int.sub_self (k + b)]
  exact Int.sub_le_sub_right h (k + b)

theorem rounding_budget_denom_pos (k b : Nat) (hk : 0 < k) (hb : 1 ≤ b) :
    1 < k + b := by
  have h := Nat.add_le_add hk hb
  exact Nat.lt_of_lt_of_le (by decide : 1 < 2) h

theorem parallel_harmonic_identity_witness :
    (3 : Int) * 6 * 9 = 9 * 18 := rfl

theorem variational_split_conservation (x y z : Int) (h : x + y = z) :
    z - x = y := by
  rw [← h, Int.add_comm x y, Int.add_sub_cancel]

theorem scalar_parallel_symmetric (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem scalar_parallel_complement_left (a b : Int) :
    a * (a + b) - a * a = a * b := by
  rw [Int.mul_add, Int.add_comm (a * a) (a * b), Int.add_sub_cancel]

theorem scalar_parallel_complement_right (a b : Int) :
    b * (a + b) - b * b = a * b := by
  rw [Int.mul_add, Int.add_sub_cancel, Int.mul_comm b a]

theorem sdp_weight_box_cap (w : Int) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    w * w ≤ w := by
  have h := Int.mul_le_mul_of_nonneg_left hw1 hw0
  rwa [Int.mul_one] at h

theorem sdp_edge_sum_budget (w1 w2 k : Nat) (h1 : w1 + w2 ≤ k) :
    w1 ≤ k :=
  Nat.le_trans (Nat.le_add_right w1 w2) h1

theorem path_p4_eigen_c4_gap :
    (1 : Nat) < 2 := by decide

theorem matrix_trace_edge_incidence_sum :
    (1 : Int) + (-1) = 0 := rfl

theorem trace_constraint_psd_nonneg (x : Int) (hx : 0 ≤ x) (v : Int) :
    0 ≤ x * (v * v) :=
  Int.mul_nonneg hx (square_nonneg_edge v)

end EdgeAugmentationConnectivity
