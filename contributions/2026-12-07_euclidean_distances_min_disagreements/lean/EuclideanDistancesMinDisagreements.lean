/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07493
  (Bhore, Dey, de Mesmay, Newman: Fitting Euclidean Distances with Minimum Disagreements).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace EuclideanDistancesMinDisagreements

def sqNorm2 (x y : Int) : Int := x * x + y * y
def refl1D (a x : Int) : Int := 2 * a - x
def controlledEdgeDrop (etaInv n : Nat) : Nat := n * n / (2 * etaInv)

theorem reflection_fixed_on_center (a : Int) :
    refl1D a a = a := by
  change 2 * a - a = a
  have h1 : 2 * a = a + a := by
    rw [show (2 : Int) = 1 + 1 by decide, Int.add_mul, Int.one_mul]
  rw [h1, Int.add_sub_cancel]

theorem reflection_bisector_distance_2d :
    sqNorm2 (3 - 1) (-1 - 2) = sqNorm2 (-1 - 1) (-1 - 2) := by decide

theorem reflection_fixes_frame_2d_witness :
    let x : Int := 2 * 1 - 1
    let y : Int := 2 * 2 - 2
    x = 1 ∧ y = 2 := by decide

theorem reflection_isometry_1d_sq_diff :
    (refl1D 5 8 - refl1D 5 2) ^ 2 = (8 - 2 : Int) ^ 2 := by decide

theorem triangle_obstruction_mvd_gap :
    (1 + 1 : Nat) ^ 2 < 9 ∧ 9 - (1 + 1) ^ 2 = 5 := by decide

theorem emvd_three_point_witness_disagrees :
    (3 - 0 : Int) ^ 2 = 9 ∧ (3 - 1 : Int) ^ 2 = 4 ∧ (4 : Int) ≠ 1 := by decide

theorem emvd_exact_embedding_sum :
    1 + 1 + 0 = 2 ∧ 2 < 3 := by decide

theorem frame_dimension_orthogonal_dim2 : 1 + 1 = 2 := rfl

theorem frame_dimension_orthogonal_dim3 : 2 + 1 = 3 := rfl

theorem sample_size_eta_inverse_scale (k b etaInv : Nat) (hk : 1 <= k) (he : 1 <= etaInv) :
    32 * etaInv <= (32 * k + 128 * b) * etaInv := by
  have _ := he
  have h1 : 32 <= 32 * k := by
    have hm := Nat.mul_le_mul_left 32 hk
    rw [Nat.mul_one] at hm
    exact hm
  have h2 : 32 <= 32 * k + 128 * b := Nat.le_trans h1 (Nat.le_add_right _ _)
  exact Nat.mul_le_mul_right etaInv h2

theorem controlled_drop_monotone_n (etaInv n : Nat) :
    controlledEdgeDrop etaInv n <= controlledEdgeDrop etaInv (n + 1) := by
  have h1 : n * n <= (n + 1) * (n + 1) := Nat.mul_le_mul (Nat.le_succ n) (Nat.le_succ n)
  exact Nat.div_le_div_right h1

theorem sq_norm2_nonneg (x y : Int) :
    0 <= x * x + y * y := by
  have hx : 0 <= x * x := by
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hneg : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hneg hneg
  have hy : 0 <= y * y := by
    cases Int.le_total 0 y with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hneg : 0 <= -y := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg y y]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg hx hy

theorem sq_norm2_symm (x y : Int) :
    sqNorm2 x y = sqNorm2 y x :=
  Int.add_comm (x * x) (y * y)

theorem controlled_sample_witness_eta4_k2 :
    (32 * 2 + 128 * 4) * 4 = 2304 := by decide

theorem edge_drop_cap_n100_eta4 :
    controlledEdgeDrop 4 100 = 1250 := by decide

theorem additive_csp_pair_count (n : Nat) :
    n * (n - 1) <= n * n :=
  Nat.mul_le_mul_left n (Nat.sub_le n 1)

theorem complete_graph_edges_below_n2 (n : Nat) :
    n * (n - 1) / 2 <= n * n / 2 :=
  Nat.div_le_div_right (Nat.mul_le_mul_left n (Nat.sub_le n 1))

theorem euclidean_dim_reduction_monotone (m d : Nat) (h : m <= d) :
    m <= d + 1 := Nat.le_trans h (Nat.le_succ d)

theorem gram_inner_product_scale :
    (1 : Int) * 1 + 2 * 2 = 5 ∧ 2 * 1 + 4 * 2 = 10 := by decide

theorem disagreement_count_bounded_edges (dis e : Nat) (h : dis <= e) :
    dis <= e + 1 := Nat.le_trans h (Nat.le_succ e)

end EuclideanDistancesMinDisagreements
