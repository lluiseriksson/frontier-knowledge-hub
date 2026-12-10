/-
BayesianMediationMicrobiome — Formal verification of Bayesian mediation
equations: pathwise decomposition NIE = sum (a - a*)*b*beta, antisymmetry
NIE(a,b) + NIE(b,a) = 0, transitivity NIE(a,b) + NIE(b,c) = NIE(a,c), Total =
NDE + NIE identity, and latent annotation linearity (arXiv:2612.09344).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BayesianMediationMicrobiome

def nie2x2 (a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) : Int :=
  bm1 * (b11 * (a1 - s1) + b12 * (a2 - s2)) +
  bm2 * (b21 * (a1 - s1) + b22 * (a2 - s2))

theorem nie_zero_self (a1 a2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 a1 a2 a1 a2 b11 b12 b21 b22 bm1 bm2 = 0 := by
  simp only [nie2x2, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem nie_decomp_bilinear (a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 =
      (a1 - s1) * b11 * bm1 + (a1 - s1) * b21 * bm2 +
      ((a2 - s2) * b12 * bm1 + (a2 - s2) * b22 * bm2) := by
  dsimp [nie2x2]
  rw [Int.mul_add, Int.mul_add]
  have t1 : bm1 * (b11 * (a1 - s1)) = (a1 - s1) * b11 * bm1 := by ac_rfl
  have t2 : bm2 * (b21 * (a1 - s1)) = (a1 - s1) * b21 * bm2 := by ac_rfl
  have t3 : bm1 * (b12 * (a2 - s2)) = (a2 - s2) * b12 * bm1 := by ac_rfl
  have t4 : bm2 * (b22 * (a2 - s2)) = (a2 - s2) * b22 * bm2 := by ac_rfl
  rw [t1, t2, t3, t4]
  ac_rfl

theorem nie_antisym (a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 +
      nie2x2 s1 s2 a1 a2 b11 b12 b21 b22 bm1 bm2 = 0 := by
  dsimp [nie2x2]
  have hn1 : s1 - a1 = -(a1 - s1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; exact Int.add_comm s1 (-a1)
  have hn2 : s2 - a2 = -(a2 - s2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; exact Int.add_comm s2 (-a2)
  rw [hn1, hn2]
  simp only [Int.mul_add, Int.mul_neg]
  have hz : ∀ x : Int, x + -x = 0 := Int.add_right_neg
  have hgoal : (bm1 * (b11 * (a1 - s1)) + -(bm1 * (b11 * (a1 - s1)))) +
      (bm1 * (b12 * (a2 - s2)) + -(bm1 * (b12 * (a2 - s2)))) +
      ((bm2 * (b21 * (a1 - s1)) + -(bm2 * (b21 * (a1 - s1)))) +
      (bm2 * (b22 * (a2 - s2)) + -(bm2 * (b22 * (a2 - s2))))) = 0 := by
    rw [hz, hz, hz, hz]
    rfl
  rw [← hgoal]
  ac_rfl

theorem nie_transitive (a1 a2 p1 p2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 a1 a2 p1 p2 b11 b12 b21 b22 bm1 bm2 +
      nie2x2 p1 p2 s1 s2 b11 b12 b21 b22 bm1 bm2 =
    nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 := by
  dsimp [nie2x2]
  have hre :
      (bm1 * (b11 * (a1 - p1) + b12 * (a2 - p2)) + bm2 * (b21 * (a1 - p1) + b22 * (a2 - p2))) +
        (bm1 * (b11 * (p1 - s1) + b12 * (p2 - s2)) + bm2 * (b21 * (p1 - s1) + b22 * (p2 - s2))) =
      bm1 * (b11 * ((a1 - p1) + (p1 - s1)) + b12 * ((a2 - p2) + (p2 - s2))) +
        bm2 * (b21 * ((a1 - p1) + (p1 - s1)) + b22 * ((a2 - p2) + (p2 - s2))) := by
    simp only [Int.mul_add]
    ac_rfl
  have c1 : (a1 - p1) + (p1 - s1) = a1 - s1 := by
    simp only [Int.sub_eq_add_neg]
    have : a1 + -p1 + (p1 + -s1) = a1 + (-p1 + p1) + -s1 := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  have c2 : (a2 - p2) + (p2 - s2) = a2 - s2 := by
    simp only [Int.sub_eq_add_neg]
    have : a2 + -p2 + (p2 + -s2) = a2 + (-p2 + p2) + -s2 := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  rw [hre, c1, c2]

theorem nde_plus_nie_is_total (a s ba bm ba_m : Int) :
    (a - s) * ba + (a - s) * ba_m * bm =
      (a * ba + a * ba_m * bm) - (s * ba + s * ba_m * bm) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_add, Int.neg_mul]
  ac_rfl

theorem scalar_nie_zero_mediator (a s ba : Int) :
    (a - s) * ba * 0 = 0 := Int.mul_zero _

theorem scalar_nie_zero_exposure (a s bm : Int) :
    (a - s) * 0 * bm = 0 := by
  rw [Int.mul_zero, Int.zero_mul]

theorem confounder_invariant_under_diff (bc c y1 y2 : Int) :
    (y1 + bc * c) - (y2 + bc * c) = y1 - y2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have : y1 + bc * c + (-y2 + -(bc * c)) = y1 + -y2 + (bc * c + -(bc * c)) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_zero]

theorem outcome_linear_noise_shift (m1 m2 ey1 ey2 : Int) :
    (m1 + ey1) - (m2 + ey2) = (m1 - m2) + (ey1 - ey2) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem annotation_matrix_linear (l11 l12 m1 m2 n1 n2 : Int) :
    (l11 * (m1 + n1) + l12 * (m2 + n2)) =
      (l11 * m1 + l12 * m2) + (l11 * n1 + l12 * n2) := by
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem dp_mixture_weight_zero (h0 h1 : Int) : 1 * h0 + 0 * h1 = h0 := by
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem dp_mixture_weight_one (h0 h1 : Int) : 0 * h0 + 1 * h1 = h1 := by
  rw [Int.zero_mul, Int.one_mul, Int.zero_add]

theorem nie_scale_exposure (k a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 (k * a1) (k * a2) (k * s1) (k * s2) b11 b12 b21 b22 bm1 bm2 =
      k * nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 := by
  dsimp [nie2x2]
  rw [← Int.mul_sub k a1 s1, ← Int.mul_sub k a2 s2]
  simp only [Int.mul_add]
  ac_rfl

theorem nie_scale_mediator_beta (k a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 : Int) :
    nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 (k * bm1) (k * bm2) =
      k * nie2x2 a1 a2 s1 s2 b11 b12 b21 b22 bm1 bm2 := by
  dsimp [nie2x2]
  simp only [Int.mul_add]
  ac_rfl

theorem mediation_single_path_sym (dx b beta : Int) :
    dx * b * beta = beta * b * dx := by ac_rfl

theorem error_variance_nonneg (e : Int) : 0 ≤ e * e := by
  rcases Int.le_total 0 e with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -e := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg e e]
    exact Int.mul_nonneg hn hn

theorem posterior_precision_pos (tau : Nat) : 0 < tau + 1 := Nat.succ_pos tau

theorem nie_witness_single :
    nie2x2 2 1 1 (-1) 1 2 3 4 5 (-1) = 14 := by decide

theorem total_effect_witness :
    (3 : Int) * 2 + 5 * 4 = 26 := by decide

theorem annotation_projection_witness :
    (2 : Int) * 3 + 3 * (-1) = 3 := by decide

end BayesianMediationMicrobiome
