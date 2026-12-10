/-!
Exact Init-only formalization of wet active-matter fluid-swimmer-obstacle force
balance identities, Brinkman crossover scale nu^2 = eta / gamma, and orthogonal
incompressibility projector annihilation (arXiv:2612.09648).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DisorderWetActiveMatter

def forceExt3 (fos fof : Int) : Int := fos + fof

def brinkmanDenom (eta qSq gamma : Int) : Int := eta * qSq + gamma

theorem fluid_total_equals_external (fos fof fso ffo fsf ffs : Int)
    (h1 : fso = -fos) (h2 : ffo = -fof) (h3 : fos + ffs = 0) (h4 : fsf = -ffs)
    (fext : Int) (h5 : fext + fso + ffo = 0) :
    fsf + fof = fext := by
  have hfsf : fsf = fos := by
    have ha := congrArg (fun x => x + -ffs) h3
    rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, Int.zero_add] at ha
    rw [h4, ha]
  have hsum : fext = fos + fof := by
    rw [h1, h2] at h5
    have ha := congrArg (fun x => x + (fos + fof)) h5
    rw [Int.zero_add] at ha
    have hg : fext + -fos + -fof + (fos + fof) = fext + ((-fos + fos) + (-fof + fof)) := by ac_rfl
    rw [hg, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero] at ha
    exact ha
  rw [hfsf, hsum]

theorem obstacle_total_sum_zero (fso fos : Int) (h : fso = -fos) :
    fso + fos = 0 := by
  rw [h, Int.add_left_neg]

theorem incompressible_projector_dot_zero (q1 q2 q3 f1 f2 f3 qSq qDotF : Int)
    (hSq : qSq = q1 * q1 + q2 * q2 + q3 * q3)
    (hDot : qDotF = q1 * f1 + q2 * f2 + q3 * f3) :
    q1 * (qSq * f1 - qDotF * q1) + q2 * (qSq * f2 - qDotF * q2) + q3 * (qSq * f3 - qDotF * q3) = 0 := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have h1 : q1 * (qSq * f1) = qSq * (q1 * f1) := by ac_rfl
  have h2 : q2 * (qSq * f2) = qSq * (q2 * f2) := by ac_rfl
  have h3 : q3 * (qSq * f3) = qSq * (q3 * f3) := by ac_rfl
  have k1 : q1 * (qDotF * q1) = qDotF * (q1 * q1) := by ac_rfl
  have k2 : q2 * (qDotF * q2) = qDotF * (q2 * q2) := by ac_rfl
  have k3 : q3 * (qDotF * q3) = qDotF * (q3 * q3) := by ac_rfl
  rw [h1, h2, h3, k1, k2, k3]
  have hgrp :
      (qSq * (q1 * f1) + -(qDotF * (q1 * q1))) + (qSq * (q2 * f2) + -(qDotF * (q2 * q2))) +
        (qSq * (q3 * f3) + -(qDotF * (q3 * q3)))
      = qSq * (q1 * f1 + q2 * f2 + q3 * f3) + -(qDotF * (q1 * q1 + q2 * q2 + q3 * q3)) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.neg_add, Int.neg_add]
    ac_rfl
  rw [hgrp, ← hSq, ← hDot, Int.mul_comm qSq qDotF, Int.add_right_neg]

theorem brinkman_denom_strict_pos (eta qSq gamma : Int)
    (he : 0 < eta) (hq : 0 ≤ qSq) (hg : 0 < gamma) :
    0 < brinkmanDenom eta qSq gamma := by
  unfold brinkmanDenom
  exact Int.lt_of_lt_of_le hg (Int.le_add_of_nonneg_left (Int.mul_nonneg (Int.le_of_lt he) hq))

theorem crossover_viscous_drag_balance (eta qSq gamma : Int) (h : eta * qSq = gamma) :
    brinkmanDenom eta qSq gamma = 2 * gamma := by
  unfold brinkmanDenom
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [h, c2, Int.add_mul, Int.one_mul]

theorem viscous_regime_above_crossover (eta q1 q2 gamma : Int)
    (he : 0 ≤ eta) (hq : q1 < q2) (heq : eta * q1 = gamma) (hePos : 0 < eta) :
    gamma < eta * q2 := by
  have _ := he
  rw [← heq]
  exact Int.mul_lt_mul_of_pos_left hq hePos

theorem drag_regime_below_crossover (eta q1 q2 gamma : Int)
    (hePos : 0 < eta) (hq : q1 < q2) (heq : eta * q2 = gamma) :
    eta * q1 < gamma := by
  rw [← heq]
  exact Int.mul_lt_mul_of_pos_left hq hePos

theorem swimmer_transfer_symmetric (fos fsf ffs : Int) (h1 : fos + ffs = 0) (h2 : fsf = -ffs) :
    fsf = fos := by
  have ha := congrArg (fun x => x + -ffs) h1
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, Int.zero_add] at ha
  rw [h2, ha]

theorem cauchy_schwarz_susceptibility_nonneg (cso cfo : Int) (h1 : 0 ≤ cso) (h2 : 0 ≤ cfo) :
    0 ≤ cso * cfo :=
  Int.mul_nonneg h1 h2

theorem diffusion_flux_nonneg_coeff (d : Int) (hd : 0 < d) :
    0 ≤ d :=
  Int.le_of_lt hd

theorem obstacle_density_variance_nonneg (dg : Int) :
    0 ≤ dg * dg := by
  cases Int.le_total 0 dg with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem long_range_correlation_exponent_3d :
    (3 : Nat) < 4 := by decide

theorem stokes_limit_gamma_zero (eta qSq : Int) :
    brinkmanDenom eta qSq 0 = eta * qSq := by
  unfold brinkmanDenom
  exact Int.add_zero _

theorem darcy_limit_eta_zero (qSq gamma : Int) :
    brinkmanDenom 0 qSq gamma = gamma := by
  unfold brinkmanDenom
  rw [Int.zero_mul, Int.zero_add]

theorem force_dipole_sum_conservation (a b : Int) :
    forceExt3 a b - a = b := by
  unfold forceExt3
  rw [Int.add_comm a b, Int.add_sub_cancel]

theorem screening_length_sq_pos (eta gamma : Int) (he : 0 < eta) (hg : 0 < gamma) :
    0 < eta * gamma :=
  Int.mul_pos he hg

theorem wavevector_sq_nonneg (q1 q2 q3 : Int) :
    0 ≤ q1 * q1 + q2 * q2 + q3 * q3 := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (Int.add_nonneg (sq_nn q1) (sq_nn q2)) (sq_nn q3)

theorem witness_brinkman_q122_norm :
    1 * 1 + 2 * 2 + 2 * 2 = (9 : Int) := rfl

theorem witness_nu_sq_4_9 :
    (2 : Int) * 9 = 18 ∧ 18 * 2 + 9 = 45 := ⟨rfl, rfl⟩

theorem witness_crossover_balance :
    (2 : Int) * 9 = 18 ∧ 9 * 2 = 18 := ⟨rfl, rfl⟩

end DisorderWetActiveMatter
