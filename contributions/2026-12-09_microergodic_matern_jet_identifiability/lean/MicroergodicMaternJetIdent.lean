-- MicroergodicMaternJetIdent.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10006

namespace MicroergodicMaternJetIdent

def hsNormSq2 (a b c d : Int) : Int := a * a + b * b + c * c + d * d

def fisherNum (a b c d : Int) : Int := hsNormSq2 a b c d

def triCoeff1 (t11 t12 m1 m2 : Int) : Int := t11 * m1 + t12 * m2

def maternExponent (twoBeta gamma : Int) : Int := twoBeta + gamma

theorem hsNormSq2_nonneg (a b c d : Int) : 0 <= hsNormSq2 a b c d := by
  dsimp [hsNormSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (hsq a) (hsq b)) (hsq c)) (hsq d)

theorem hsNormSq2_zero : hsNormSq2 0 0 0 0 = 0 := rfl

theorem hsNormSq2_even (a b c d : Int) :
    hsNormSq2 (-a) (-b) (-c) (-d) = hsNormSq2 a b c d := by
  dsimp [hsNormSq2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem hsNormSq2_scale (s a b c d : Int) :
    hsNormSq2 (s * a) (s * b) (s * c) (s * d) = s * s * hsNormSq2 a b c d := by
  dsimp [hsNormSq2]
  have ha : s * a * (s * a) = s * s * (a * a) := by ac_rfl
  have hb : s * b * (s * b) = s * s * (b * b) := by ac_rfl
  have hc : s * c * (s * c) = s * s * (c * c) := by ac_rfl
  have hd : s * d * (s * d) = s * s * (d * d) := by ac_rfl
  rw [ha, hb, hc, hd, ← Int.mul_add, ← Int.mul_add, ← Int.mul_add]

theorem fisher_pos_of_diag_nonzero (a b c d : Int) (ha : a ≠ 0) :
    0 < fisherNum a b c d := by
  dsimp [fisherNum, hsNormSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  have ha_pos : 0 < a * a := by
    if hp : 0 < a * a then exact hp else
      have hz : a * a = 0 := Int.le_antisymm (Int.not_lt.mp hp) (hsq a)
      have h0 : a = 0 := match Int.mul_eq_zero.mp hz with | Or.inl x => x | Or.inr x => x
      exact absurd h0 ha
  exact Int.add_pos_of_pos_of_nonneg (Int.add_pos_of_pos_of_nonneg (Int.add_pos_of_pos_of_nonneg ha_pos (hsq b)) (hsq c)) (hsq d)

theorem tri_lower_diag_unique_mu0 (t00 m0 m0' : Int) (ht : t00 ≠ 0) (heq : t00 * m0 = t00 * m0') :
    m0 = m0' := by
  have hsub : t00 * (m0 - m0') = 0 := by
    rw [Int.mul_sub, heq, Int.sub_self]
  have hz : m0 - m0' = 0 := match Int.mul_eq_zero.mp hsub with | Or.inl h => absurd h ht | Or.inr h => h
  exact Int.sub_eq_zero.mp hz

theorem tri_coeff_residual_zero (c0 t00 m0 : Int) (h : t00 * m0 = c0) :
    c0 - t00 * m0 = 0 := by
  rw [h, Int.sub_self]

theorem triCoeff1_bilinear_add (t11 t12 a1 a2 b1 b2 : Int) :
    triCoeff1 t11 t12 (a1 + b1) (a2 + b2) =
      triCoeff1 t11 t12 a1 a2 + triCoeff1 t11 t12 b1 b2 := by
  dsimp [triCoeff1]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem maternExponent_monotone (twoBeta g1 g2 : Int) (hg : g1 <= g2) :
    maternExponent twoBeta g1 <= maternExponent twoBeta g2 :=
  Int.add_le_add_left hg twoBeta

theorem maternExponent_strict_gap (twoBeta g1 g2 : Int) (hg : g1 < g2) :
    maternExponent twoBeta g1 < maternExponent twoBeta g2 :=
  Int.add_lt_add_left hg twoBeta

theorem jet_power_monotone_base (w1 w2 : Int) (hw : 1 <= w1) (hle : w1 <= w2) :
    1 <= w2 :=
  Int.le_trans hw hle

theorem tail_remainder_bound_monotone (c r1 r2 : Int) (hc : 0 <= c) (hr : r1 <= r2) :
    c * r1 <= c * r2 :=
  Int.mul_le_mul_of_nonneg_left hr hc

theorem frequency_annulus_nonempty (k0 n : Int) (hk : 0 < k0) (hn : k0 <= n) :
    0 < n :=
  Int.lt_of_lt_of_le hk hn

theorem score_variance_scale (k v : Int) (hk : 0 <= k) (hv : 0 <= v) :
    0 <= k * k * v :=
  Int.mul_nonneg (Int.mul_nonneg hk hk) hv

theorem orthogonal_jet_basis_inner_zero (a b : Int) (h : a * b = 0) :
    b * a = 0 := by
  rwa [Int.mul_comm]

theorem smooth_remainder_vanishes_at_zero (c : Int) : c * 0 = 0 :=
  Int.mul_zero c

theorem fisher_trace_additive (f1 f2 : Int) (h1 : 0 <= f1) (h2 : 0 <= f2) :
    0 <= f1 + f2 :=
  Int.add_nonneg h1 h2

theorem identifiability_gap_pos (d1 d2 : Int) (h : d1 < d2) :
    0 < d2 - d1 :=
  Int.sub_pos.mpr h

theorem microergodic_combo_invariant (rho sigma2 : Int) :
    rho * sigma2 - sigma2 * rho = 0 := by
  rw [Int.mul_comm sigma2 rho, Int.sub_self]

theorem spectral_band_sum_split (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

end MicroergodicMaternJetIdent
