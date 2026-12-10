-- NonlocalTrafficFlowUQ.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09910

namespace NonlocalTrafficFlowUQ

def fluxStep (rho fL fR : Int) : Int := rho - (fR - fL)

def pceVarCleared (c1 c2 c3 : Int) : Int :=
  35 * (c1 * c1) + 21 * (c2 * c2) + 15 * (c3 * c3)

def sobolVar3 (a1 a2 a12 : Int) : Int :=
  3 * (a1 * a1) + 3 * (a2 * a2) + a12 * a12

theorem pce_denom_105 : (35 : Int) * 3 = 105 := rfl

theorem fluxStep_zero_flux (rho f : Int) :
    fluxStep rho f f = rho := by
  dsimp [fluxStep]
  rw [Int.sub_self, Int.sub_zero]

theorem fluxStep_telescopes_2 (r0 r1 f0 f1 f2 : Int) :
    fluxStep r0 f0 f1 + fluxStep r1 f1 f2 = r0 + r1 + (f0 - f2) := by
  dsimp [fluxStep]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : r0 + (-f1 + f0) + (r1 + (-f2 + f1)) =
      (r0 + r1) + (f0 + -f2) + (f1 + -f1) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem fluxStep_periodic_2 (r0 r1 f0 f1 : Int) :
    fluxStep r0 f0 f1 + fluxStep r1 f1 f0 = r0 + r1 := by
  rw [fluxStep_telescopes_2, Int.sub_self, Int.add_zero]

theorem fluxStep_periodic_3 (r0 r1 r2 f0 f1 f2 : Int) :
    fluxStep r0 f0 f1 + fluxStep r1 f1 f2 + fluxStep r2 f2 f0 = r0 + r1 + r2 := by
  rw [fluxStep_telescopes_2]
  dsimp [fluxStep]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : r0 + r1 + (f0 + -f2) + (r2 + (-f0 + f2)) =
      r0 + r1 + r2 + (f0 + -f0) + (f2 + -f2) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem fluxStep_monotone_rho (r1 r2 fL fR : Int) (h : r1 <= r2) :
    fluxStep r1 fL fR <= fluxStep r2 fL fR := by
  dsimp [fluxStep]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-(fR - fL))

theorem pceVarCleared_nonneg (c1 c2 c3 : Int) :
    0 <= pceVarCleared c1 c2 c3 := by
  dsimp [pceVarCleared]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 35) (sq_nn c1))
                    (Int.mul_nonneg (by decide : (0 : Int) <= 21) (sq_nn c2)))
    (Int.mul_nonneg (by decide : (0 : Int) <= 15) (sq_nn c3))

theorem pceVarCleared_zero : pceVarCleared 0 0 0 = 0 := rfl

theorem pceVarCleared_scale (k c1 c2 c3 : Int) :
    pceVarCleared (k * c1) (k * c2) (k * c3) = (k * k) * pceVarCleared c1 c2 c3 := by
  dsimp [pceVarCleared]
  have hm : ∀ c : Int, (k * c) * (k * c) = (k * k) * (c * c) := fun c => by ac_rfl
  rw [hm c1, hm c2, hm c3, Int.mul_add, Int.mul_add]
  have ha : ∀ a b : Int, a * (k * k * b) = k * k * (a * b) := fun a b => by ac_rfl
  rw [ha 35 (c1 * c1), ha 21 (c2 * c2), ha 15 (c3 * c3)]

theorem pceVarCleared_sign_flip (c1 c2 c3 : Int) :
    pceVarCleared (-c1) (-c2) (-c3) = pceVarCleared c1 c2 c3 := by
  dsimp [pceVarCleared]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem pceVarCleared_drop_mode3 (c1 c2 c3 : Int) :
    pceVarCleared c1 c2 0 <= pceVarCleared c1 c2 c3 := by
  dsimp [pceVarCleared]
  have hsq : 0 <= c3 * c3 := by
    if h : 0 <= c3 then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - c3 := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg c3 c3]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have h15 : 0 <= 15 * (c3 * c3) := Int.mul_nonneg (by decide : (0 : Int) <= 15) hsq
  rw [Int.add_zero]
  have ha := Int.add_le_add_left h15 (35 * (c1 * c1) + 21 * (c2 * c2))
  rw [Int.add_zero] at ha
  exact ha

theorem pceVarCleared_drop_mode2 (c1 c2 : Int) :
    pceVarCleared c1 0 0 <= pceVarCleared c1 c2 0 := by
  dsimp [pceVarCleared]
  have hsq : 0 <= c2 * c2 := by
    if h : 0 <= c2 then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - c2 := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg c2 c2]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have h21 : 0 <= 21 * (c2 * c2) := Int.mul_nonneg (by decide : (0 : Int) <= 21) hsq
  rw [Int.add_zero, Int.add_zero, Int.add_zero]
  have ha := Int.add_le_add_left h21 (35 * (c1 * c1))
  rw [Int.add_zero] at ha
  exact ha

theorem pceVarCleared_mode1_floor (c1 c2 c3 : Int) :
    35 * (c1 * c1) <= pceVarCleared c1 c2 c3 := by
  have h1 : 35 * (c1 * c1) = pceVarCleared c1 0 0 := by
    dsimp [pceVarCleared]
    rw [Int.add_zero, Int.add_zero]
  rw [h1]
  exact Int.le_trans (pceVarCleared_drop_mode2 c1 c2) (pceVarCleared_drop_mode3 c1 c2 c3)

theorem sobolVar3_nonneg (a1 a2 a12 : Int) :
    0 <= sobolVar3 a1 a2 a12 := by
  dsimp [sobolVar3]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 3) (sq_nn a1))
                    (Int.mul_nonneg (by decide : (0 : Int) <= 3) (sq_nn a2)))
    (sq_nn a12)

theorem sobolVar3_symm_12 (a1 a2 a12 : Int) :
    sobolVar3 a2 a1 a12 = sobolVar3 a1 a2 a12 := by
  dsimp [sobolVar3]
  rw [Int.add_comm (3 * (a2 * a2)) (3 * (a1 * a1))]

theorem sobolVar3_main1_le (a1 a2 a12 : Int) :
    3 * (a1 * a1) <= sobolVar3 a1 a2 a12 := by
  dsimp [sobolVar3]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have h2 := Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 3) (sq_nn a2)) (sq_nn a12)
  have ha := Int.add_le_add_left h2 (3 * (a1 * a1))
  rw [Int.add_zero, ← Int.add_assoc] at ha
  exact ha

theorem sobolVar3_additive_no_inter (a1 a2 : Int) :
    sobolVar3 a1 a2 0 = 3 * (a1 * a1 + a2 * a2) := by
  dsimp [sobolVar3]
  rw [Int.add_zero, Int.mul_add]

theorem sobolVar3_scale (k a1 a2 a12 : Int) :
    sobolVar3 (k * a1) (k * a2) (k * a12) = (k * k) * sobolVar3 a1 a2 a12 := by
  dsimp [sobolVar3]
  have hm : ∀ a : Int, (k * a) * (k * a) = (k * k) * (a * a) := fun a => by ac_rfl
  rw [hm a1, hm a2, hm a12, Int.mul_add, Int.mul_add]
  have ha : ∀ x : Int, 3 * (k * k * x) = k * k * (3 * x) := fun x => by ac_rfl
  rw [ha (a1 * a1), ha (a2 * a2)]

theorem youngConv_2term_monotone (w0 w1 f0 f1 bnd : Int)
    (hw0 : 0 <= w0) (hw1 : 0 <= w1) (h0 : f0 <= bnd) (h1 : f1 <= bnd) :
    w0 * f0 + w1 * f1 <= (w0 + w1) * bnd := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h0 hw0) (Int.mul_le_mul_of_nonneg_left h1 hw1)

theorem youngConv_nonneg (w0 w1 f0 f1 : Int)
    (hw0 : 0 <= w0) (hw1 : 0 <= w1) (hf0 : 0 <= f0) (hf1 : 0 <= f1) :
    0 <= w0 * f0 + w1 * f1 :=
  Int.add_nonneg (Int.mul_nonneg hw0 hf0) (Int.mul_nonneg hw1 hf1)

end NonlocalTrafficFlowUQ
