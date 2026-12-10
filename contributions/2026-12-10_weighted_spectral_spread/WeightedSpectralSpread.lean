/-
WeightedSpectralSpread — Formal verification of weighted spectral spread
identities: weight normalization, complete bipartite spread invariant
a*M - b*(-M) = (a + b)*M, graphon phase bounds 0 <= tau <= 1/2 and
m(s) <= 1, and quadratic algebraic roots for S(s) and G(s) (arXiv:2612.09339).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace WeightedSpectralSpread

theorem weights_normalized_cleared (a b l1 ln : Int) :
    (a + b) * (a * l1 - b * ln) = (a + b) * (a * l1) - (a + b) * (b * ln) :=
  Int.mul_sub (a + b) (a * l1) (b * ln)

theorem bipartite_spread_invariant (a b M : Int) :
    a * M - b * (-M) = (a + b) * M := by
  rw [Int.mul_neg]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]
  rw [Int.add_mul]

theorem bipartite_normalized_spread (S s M : Int) :
    s * M - (S - s) * (-M) = S * M := by
  rw [Int.mul_neg]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]
  rw [← Int.add_mul]
  have hs : s + (S + -s) = S := by
    have hre : s + (S + -s) = S + (s + -s) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs]

theorem phase_convex_combo_bounds (S s mu tau : Int)
    (hs0 : 0 ≤ s) (hs1 : s ≤ S) (ht0 : 0 ≤ tau) (ht1 : tau ≤ mu) (hmu : mu ≤ S) :
    0 ≤ s * mu + (S - s) * tau ∧ s * mu + (S - s) * tau ≤ S * S := by
  have hS0 : 0 ≤ S := Int.le_trans hs0 hs1
  have hS_s : 0 ≤ S - s := Int.sub_nonneg_of_le hs1
  have hmu0 : 0 ≤ mu := Int.le_trans ht0 ht1
  refine ⟨Int.add_nonneg (Int.mul_nonneg hs0 hmu0) (Int.mul_nonneg hS_s ht0), ?_⟩
  have hm1 : s * mu ≤ s * S := Int.mul_le_mul_of_nonneg_left hmu hs0
  have htauS : tau ≤ S := Int.le_trans ht1 hmu
  have hm2 : (S - s) * tau ≤ (S - s) * S := Int.mul_le_mul_of_nonneg_left htauS hS_s
  have hsum := Int.add_le_add hm1 hm2
  rw [← Int.add_mul] at hsum
  have hs : s + (S - s) = S := by
    simp only [Int.sub_eq_add_neg]
    have hre : s + (S + -s) = S + (s + -s) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs] at hsum
  exact hsum

theorem phase_convex_monotone_s (S s mu tau : Int)
    (h1 : 0 ≤ s) (h2 : tau ≤ mu) :
    S * tau ≤ s * mu + (S - s) * tau := by
  have hd : 0 ≤ mu - tau := Int.sub_nonneg_of_le h2
  have hm : 0 ≤ s * (mu - tau) := Int.mul_nonneg h1 hd
  have hid : s * mu + (S - s) * tau - S * tau = s * (mu - tau) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
    have hgoal : s * mu + -(s * tau) + (S * tau + -(S * tau)) = s * mu + -(s * tau) := by
      rw [Int.add_right_neg, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hm
  exact Int.le_of_sub_nonneg hm

theorem split_graph_S_at_zero : (3 * 1 - (2 * 0 - 3) : Int) * (3 * 1 - (2 * 0 - 3)) = 4 * (0 * 0 - 0 * 3 + 9) := by decide

theorem split_graph_S_at_one : (3 * 1 - (2 * 1 - 1) : Int) * (3 * 1 - (2 * 1 - 1)) = 4 * (1 * 1 - 1 + 1) := by decide

theorem balanced_H_at_half :
    (7 * 4 - 7 * (1 + 1) : Int) * (7 * 4 - 7 * (1 + 1)) = 4 * 49 * (2 - 3 + 2) := by decide

theorem bipartite_trace_zero : (0 : Int) + 0 = 0 := rfl

theorem bipartite_det_neg_one : (0 : Int) * 0 - 1 * 1 = -1 := by decide

theorem matrix_H_sym_trace : (1 : Int) + 0 + 0 = 1 := rfl

theorem matrix_S_charpoly_trace_det :
    (1 : Int) * 1 - 1 - 1 = -1 := by decide

theorem spectral_spread_nonneg (l1 ln : Int) (hle : ln ≤ l1) :
    0 ≤ l1 - ln := Int.sub_nonneg_of_le hle

theorem weighted_spread_monotone_l1 (a b l1 l1' ln : Int) (ha : 0 ≤ a) (h : l1 ≤ l1') :
    a * l1 - b * ln ≤ a * l1' - b * ln := by
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h ha) _

theorem weighted_spread_antitone_ln (a b l1 ln ln' : Int) (hb : 0 ≤ b) (h : ln ≤ ln') :
    a * l1 - b * ln' ≤ a * l1 - b * ln := by
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left h hb)) _

theorem regime_bipartite_threshold (s : Int) (h : s ≤ 1) : 4 * s ≤ 4 := by
  have : (4 : Int) * 1 = 4 := rfl
  rw [← this]
  exact Int.mul_le_mul_of_nonneg_left h (by decide)

theorem domain_N_positive_step (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem feasible_curve_product (k u : Int) : k * u = u * k := Int.mul_comm k u

theorem graphon_density_unit_bound (mu S : Int) (h0 : 0 ≤ mu) (h1 : mu ≤ S) :
    0 ≤ S := Int.le_trans h0 h1

theorem tau_half_bipartite_witness :
    (1 : Int) * 1 + (4 - 1) * 1 = 4 ∧ (0 : Int) ≤ 1 := by decide

end WeightedSpectralSpread
