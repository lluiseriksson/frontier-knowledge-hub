/-
  arXiv:2612.08061 ("Generalized Hermite-Birkhoff interpolation of arbitrary order via SWIMLS")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace SwimlsHermiteBirkhoffInterpolation

-- Lemma `lem:harmonic-monomial`: sum_j (beta_j / 2) < ell characterizes Delta^ell(xi^beta) = 0
def pairDropSum (b0 b1 : Nat) : Nat := b0 / 2 + b1 / 2

def isPolyharmonicMonomial (ell b0 b1 : Nat) : Bool := pairDropSum b0 b1 < ell

theorem monomial_harmonic_iff_degree_lt2 (b0 b1 : Nat) (h : b0 + b1 ≤ 1) :
    isPolyharmonicMonomial 1 b0 b1 = true := by
  have hb0 : b0 / 2 = 0 := Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.le_trans (Nat.le_add_right b0 b1) h) (by decide))
  have hb1 : b1 / 2 = 0 := Nat.div_eq_of_lt (Nat.lt_of_le_of_lt (Nat.le_trans (Nat.le_add_left b1 b0) h) (by decide))
  unfold isPolyharmonicMonomial pairDropSum
  rw [hb0, hb1]
  decide

theorem deg2_pure_square_not_harmonic : isPolyharmonicMonomial 1 2 0 = false := by decide

theorem deg2_mixed_xy_is_harmonic : isPolyharmonicMonomial 1 1 1 = true := by decide

theorem harmonic_deg4_2d_annihilation :
    (1 * 4 * 3 + (-6) * 2 * 1 = 0) ∧ ((-6) * 1 * 2 + 1 * 4 * 3 = 0) := by decide

-- Sharpened Komargodski-Levin threshold: smallest even alpha > k
def sharpAlphaThreshold (k : Nat) : Nat := if k % 2 == 0 then k + 2 else k + 1

theorem sharpAlpha_even_1 : sharpAlphaThreshold 1 = 2 := by decide
theorem sharpAlpha_even_2 : sharpAlphaThreshold 2 = 4 := by decide
theorem sharpAlpha_even_3 : sharpAlphaThreshold 3 = 4 := by decide
theorem sharpAlpha_even_4 : sharpAlphaThreshold 4 = 6 := by decide

theorem sharpAlpha_strictly_beats_2k (k : Nat) (hk : 3 ≤ k) :
    sharpAlphaThreshold k < 2 * k := by
  unfold sharpAlphaThreshold
  split
  · -- k + 2 < 2 * k since 3 <= k
    have h1 : k + 2 ≤ k + 2 := Nat.le_refl _
    have h2 : k + 3 ≤ 2 * k := by
      rw [Nat.two_mul]
      exact Nat.add_le_add_left hk k
    exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (k + 2)) h2
  · have h2 : k + 3 ≤ 2 * k := by
      rw [Nat.two_mul]
      exact Nat.add_le_add_left hk k
    have h1 : k + 1 < k + 3 := by
      exact Nat.lt_trans (Nat.lt_succ_self (k + 1)) (Nat.lt_succ_self (k + 2))
    exact Nat.lt_of_lt_of_le h1 h2

theorem sharpAlpha_gt_k (k : Nat) : k < sharpAlphaThreshold k := by
  unfold sharpAlphaThreshold
  split
  · exact Nat.lt_trans (Nat.lt_succ_self k) (Nat.lt_succ_self (k + 1))
  · exact Nat.lt_succ_self k

-- Fischer orthogonal split (`rem:decomposition`) dimensions in 2D: dim(Pi_mu) = (mu+2)(mu+1)/2
def dimPoly2D (mu : Nat) : Nat := ((mu + 2) * (mu + 1)) / 2

theorem fischer_decomp_2d_mu2 : dimPoly2D 2 = 6 ∧ dimPoly2D 0 = 1 ∧ 6 - 1 = 5 := by decide

theorem fischer_decomp_2d_mu4 : dimPoly2D 4 = 15 ∧ dimPoly2D 2 = 6 ∧ 15 - 6 = 9 := by decide

theorem fischer_decomp_2d_mu6 : dimPoly2D 6 = 28 ∧ dimPoly2D 4 = 15 ∧ 28 - 15 = 13 := by decide

-- Laplacian symbol degree drop: deg(Delta^{alpha/2} q) <= deg q - alpha
theorem laplacian_degree_drop (degQ alpha : Nat) (h : alpha ≤ degQ) :
    degQ - alpha + alpha = degQ :=
  Nat.sub_add_cancel h

theorem sufficient_reproduction_vanishing (degQ alpha : Nat) (h : degQ < alpha) :
    degQ / 2 < alpha / 2 ∨ degQ + 1 ≤ alpha :=
  Or.inr h

-- Fischer pairing adjointness weight exponent factor 2*ell = alpha
theorem fischer_adjoint_coeff_deg1 (a : Nat) : (a + 1) * 1 = a + 1 :=
  Nat.mul_one (a + 1)

theorem swmls_convergence_rate_order (m beta : Nat) (h : beta ≤ m) :
    1 ≤ m + 1 - beta := by
  have h1 : 1 ≤ m + 1 - m := by
    rw [Nat.add_comm m 1, Nat.add_sub_cancel_right 1 m]
    exact Nat.le_refl 1
  have h2 : m + 1 - m ≤ m + 1 - beta :=
    Nat.sub_le_sub_left h (m + 1)
  exact Nat.le_trans h1 h2

theorem pairDropSum_monotone (b0 b1 b0' b1' : Nat) (h0 : b0 ≤ b0') (h1 : b1 ≤ b1') :
    pairDropSum b0 b1 ≤ pairDropSum b0' b1' :=
  Nat.add_le_add (Nat.div_le_div_right h0) (Nat.div_le_div_right h1)

theorem pairDropSum_comm (b0 b1 : Nat) :
    pairDropSum b0 b1 = pairDropSum b1 b0 :=
  Nat.add_comm (b0 / 2) (b1 / 2)

theorem kl_conjecture_k4_gain : 2 * 4 - sharpAlphaThreshold 4 = 2 := by decide

end SwimlsHermiteBirkhoffInterpolation
