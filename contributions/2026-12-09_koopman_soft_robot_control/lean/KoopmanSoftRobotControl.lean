-- KoopmanSoftRobotControl.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09952

namespace KoopmanSoftRobotControl

def koopStep (a z b u : Int) : Int := a * z + b * u

def lyapQuad (p1 p2 z1 z2 : Int) : Int := p1 * (z1 * z1) + p2 * (z2 * z2)

def zScoreDiff (alpha z mu beta : Int) : Int := (alpha * z + beta) - (alpha * mu + beta)

def ridgeObj (err w lam : Int) : Int := err * err + lam * (w * w)

theorem koopStep_two_step_duhamel (a z b u0 u1 : Int) :
    koopStep a (koopStep a z b u0) b u1 = (a * a) * z + a * (b * u0) + b * u1 := by
  dsimp [koopStep]
  rw [Int.mul_add, ← Int.mul_assoc a a z]

theorem koopStep_superposition (a z1 z2 b u1 u2 : Int) :
    koopStep a (z1 + z2) b (u1 + u2) = koopStep a z1 b u1 + koopStep a z2 b u2 := by
  dsimp [koopStep]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem koopStep_zero_input (a z b : Int) :
    koopStep a z b 0 = a * z := by
  dsimp [koopStep]
  rw [Int.mul_zero, Int.add_zero]

theorem koopStep_zero_state (a b u : Int) :
    koopStep a 0 b u = b * u := by
  dsimp [koopStep]
  rw [Int.mul_zero, Int.zero_add]

theorem koopStep_odd (a z b u : Int) :
    koopStep a (-z) b (-u) = -koopStep a z b u := by
  dsimp [koopStep]
  rw [Int.mul_neg, Int.mul_neg, Int.neg_add]

theorem lyapQuad_nonneg (p1 p2 z1 z2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= lyapQuad p1 p2 z1 z2 := by
  dsimp [lyapQuad]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.mul_nonneg h1 (hsq z1)) (Int.mul_nonneg h2 (hsq z2))

theorem koopStep_two_step_zero_input (a z b : Int) :
    koopStep a (koopStep a z b 0) b 0 = (a * a) * z := by
  rw [koopStep_zero_input, koopStep_zero_input, ← Int.mul_assoc]

theorem lyapQuad_zero_eval (p1 p2 : Int) : lyapQuad p1 p2 0 0 = 0 := by
  dsimp [lyapQuad]
  simp only [Int.mul_zero, Int.add_zero]

theorem lyapQuad_even (p1 p2 z1 z2 : Int) :
    lyapQuad p1 p2 (-z1) (-z2) = lyapQuad p1 p2 z1 z2 := by
  dsimp [lyapQuad]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem lyapQuad_monotone_p (p1 p2 q1 q2 z1 z2 : Int) (h1 : p1 <= q1) (h2 : p2 <= q2) :
    lyapQuad p1 p2 z1 z2 <= lyapQuad q1 q2 z1 z2 := by
  dsimp [lyapQuad]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 (hsq z1)) (Int.mul_le_mul_of_nonneg_right h2 (hsq z2))

theorem lyapQuad_contraction_margin (v0 v1 : Int) (h : v1 <= v0) :
    0 <= v0 - v1 :=
  Int.sub_nonneg.mpr h

theorem zScoreDiff_shift_scale_invariant (alpha z mu beta : Int) :
    zScoreDiff alpha z mu beta = alpha * (z - mu) := by
  dsimp [zScoreDiff]
  rw [Int.sub_eq_add_neg, Int.neg_add]
  have ha : alpha * z + beta + (-(alpha * mu) + -beta) =
      (alpha * z + -(alpha * mu)) + (beta + -beta) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero, Int.mul_sub, Int.sub_eq_add_neg]

theorem zScoreDiff_centered_sum (alpha z1 z2 mu beta : Int) (hmean : z1 + z2 = 2 * mu) :
    zScoreDiff alpha z1 mu beta + zScoreDiff alpha z2 mu beta = 0 := by
  rw [zScoreDiff_shift_scale_invariant, zScoreDiff_shift_scale_invariant]
  rw [← Int.mul_add]
  have h0 : z1 - mu + (z2 - mu) = 0 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have ha : z1 + -mu + (z2 + -mu) = (z1 + z2) + (-mu + -mu) := by ac_rfl
    have h2m : -mu + -mu = -(2 * mu) := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.neg_add]
    rw [ha, hmean, h2m, Int.add_right_neg]
  rw [h0, Int.mul_zero]

theorem ridgeObj_nonneg (err w lam : Int) (hlam : 0 <= lam) :
    0 <= ridgeObj err w lam := by
  dsimp [ridgeObj]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (hsq err) (Int.mul_nonneg hlam (hsq w))

theorem ridgeObj_zero : ridgeObj 0 0 1 = 0 := rfl

theorem ridgeObj_monotone_lam (err w l1 l2 : Int) (hl : l1 <= l2) :
    ridgeObj err w l1 <= ridgeObj err w l2 := by
  dsimp [ridgeObj]
  have hw : 0 <= w * w := by
    if h : 0 <= w then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - w := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg w w]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hw) (err * err)

theorem schur_p_lyap_q00_sample : 4 * (4 : Int) - 4 * 1 = 12 := rfl

theorem schur_detQ_sample : (3 : Int) * 31 - 1 * 1 = 92 := rfl

theorem koop_step_zero_bias (z mu : Int) (h : z = mu) :
    zScoreDiff 5 z mu 11 = 0 := by
  rw [zScoreDiff_shift_scale_invariant, h, Int.sub_self, Int.mul_zero]

theorem koopman_stability_decay_step (vPrev vCur q : Int) (hq : 0 < q) (h : vCur = vPrev - q) :
    vCur < vPrev := by
  rw [h]
  have hs : vPrev - (vPrev - q) = q := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : vPrev + (-vPrev + q) = (vPrev + -vPrev) + q := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [← hs] at hq
  exact Int.sub_pos.mp hq

end KoopmanSoftRobotControl
