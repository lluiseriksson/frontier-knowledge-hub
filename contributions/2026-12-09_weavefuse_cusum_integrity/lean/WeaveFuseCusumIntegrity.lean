/-
  arXiv:2612.10896 — WeaveFuse Coordinate Fusion & CUSUM Drift Screening Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace WeaveFuseCusumIntegrity

def reluInt (x : Int) : Int := if _ : 0 <= x then x else 0

def coordMix2 (a1 a2 w1 w2 : Int) : Int := a1 * w1 + a2 * w2

def cusumInc (dCurr dPrev : Int) : Int := reluInt (dCurr - dPrev)

def cusumState (sPrev g c : Int) : Int := reluInt (sPrev + g - c)

def tauFloor (aDelta tauMin : Int) : Int := if _ : tauMin <= aDelta then aDelta else tauMin

theorem reluInt_nonneg (x : Int) : 0 <= reluInt x := by
  unfold reluInt
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl 0

theorem reluInt_ge_arg (x : Int) : x <= reluInt x := by
  unfold reluInt
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl x
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total 0 x with
    | Or.inl hx => exact False.elim (h hx)
    | Or.inr hx => exact hx

theorem reluInt_eq_self {x : Int} (h : 0 <= x) : reluInt x = x := by
  unfold reluInt
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h' => rw [dite_eq_left h']
  | isFalse h' => exact False.elim (h' h)

theorem reluInt_eq_zero {x : Int} (h : x <= 0) : reluInt x = 0 := by
  unfold reluInt
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h' => rw [dite_eq_left h']; exact Int.le_antisymm h h'
  | isFalse h' => rw [dite_eq_right h']

theorem reluInt_mono {x y : Int} (h : x <= y) : reluInt x <= reluInt y := by
  unfold reluInt
  match (inferInstance : Decidable (0 <= x)), (inferInstance : Decidable (0 <= y)) with
  | isTrue hx, isTrue hy => rw [dite_eq_left hx, dite_eq_left hy]; exact h
  | isFalse hx, isTrue hy => rw [dite_eq_right hx, dite_eq_left hy]; exact hy
  | isFalse hx, isFalse hy => rw [dite_eq_right hx, dite_eq_right hy]; exact Int.le_refl 0
  | isTrue hx, isFalse hy => exact False.elim (hy (Int.le_trans hx h))

theorem coordMix2_ge_min {lo a1 a2 w1 w2 : Int}
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (h1 : lo <= w1) (h2 : lo <= w2) :
    (a1 + a2) * lo <= coordMix2 a1 a2 w1 w2 := by
  unfold coordMix2
  rw [Int.add_mul a1 a2 lo]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 ha1) (Int.mul_le_mul_of_nonneg_left h2 ha2)

theorem coordMix2_le_max {hi a1 a2 w1 w2 : Int}
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (h1 : w1 <= hi) (h2 : w2 <= hi) :
    coordMix2 a1 a2 w1 w2 <= (a1 + a2) * hi := by
  unfold coordMix2
  rw [Int.add_mul a1 a2 hi]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 ha1) (Int.mul_le_mul_of_nonneg_left h2 ha2)

theorem coordMix2_const (a1 a2 w : Int) : coordMix2 a1 a2 w w = (a1 + a2) * w := by
  unfold coordMix2
  rw [<- Int.add_mul a1 a2 w]

theorem coordMix2_shift (a1 a2 w1 w2 s : Int) :
    coordMix2 a1 a2 (w1 + s) (w2 + s) = coordMix2 a1 a2 w1 w2 + (a1 + a2) * s := by
  unfold coordMix2
  rw [Int.mul_add a1 w1 s, Int.mul_add a2 w2 s, Int.add_mul a1 a2 s]
  rw [Int.add_assoc (a1 * w1) (a1 * s) (a2 * w2 + a2 * s)]
  rw [Int.add_comm (a1 * s) (a2 * w2 + a2 * s), Int.add_assoc (a2 * w2) (a2 * s) (a1 * s)]
  rw [Int.add_comm (a2 * s) (a1 * s), <- Int.add_assoc (a1 * w1) (a2 * w2) (a1 * s + a2 * s)]

theorem cusumInc_nonneg (dCurr dPrev : Int) : 0 <= cusumInc dCurr dPrev :=
  reluInt_nonneg (dCurr - dPrev)

theorem cusumInc_zero_drop {dCurr dPrev : Int} (h : dCurr <= dPrev) :
    cusumInc dCurr dPrev = 0 := by
  unfold cusumInc
  apply reluInt_eq_zero
  rw [@Int.sub_eq_add_neg dCurr dPrev]
  have hn := Int.add_le_add_right h (-dPrev)
  rw [Int.add_right_neg] at hn
  exact hn

theorem cusumInc_strict_rise {dCurr dPrev : Int} (h : dPrev <= dCurr) :
    cusumInc dCurr dPrev = dCurr - dPrev :=
  reluInt_eq_self (Int.sub_nonneg_of_le h)

theorem cusumState_nonneg (sPrev g c : Int) : 0 <= cusumState sPrev g c :=
  reluInt_nonneg (sPrev + g - c)

theorem cusumState_calm {sPrev g c : Int} (h : sPrev + g <= c) :
    cusumState sPrev g c = 0 := by
  unfold cusumState
  apply reluInt_eq_zero
  rw [@Int.sub_eq_add_neg (sPrev + g) c]
  have hn := Int.add_le_add_right h (-c)
  rw [Int.add_right_neg] at hn
  exact hn

theorem cusumState_alarm {sPrev g c : Int} (h : c <= sPrev + g) :
    cusumState sPrev g c = sPrev + g - c :=
  reluInt_eq_self (Int.sub_nonneg_of_le h)

theorem cusumState_mono_prev {s1 s2 g c : Int} (h : s1 <= s2) :
    cusumState s1 g c <= cusumState s2 g c :=
  reluInt_mono (Int.sub_le_sub_right (Int.add_le_add_right h g) c)

theorem cusumState_mono_gain {sPrev g1 g2 c : Int} (h : g1 <= g2) :
    cusumState sPrev g1 c <= cusumState sPrev g2 c :=
  reluInt_mono (Int.sub_le_sub_right (Int.add_le_add_left h sPrev) c)

theorem cusumState_anti_c {sPrev g c1 c2 : Int} (h : c1 <= c2) :
    cusumState sPrev g c2 <= cusumState sPrev g c1 := by
  unfold cusumState
  rw [@Int.sub_eq_add_neg (sPrev + g) c2, @Int.sub_eq_add_neg (sPrev + g) c1]
  exact reluInt_mono (Int.add_le_add_left (Int.neg_le_neg h) (sPrev + g))

theorem tauFloor_ge_min (aDelta tauMin : Int) : tauMin <= tauFloor aDelta tauMin := by
  unfold tauFloor
  match (inferInstance : Decidable (tauMin <= aDelta)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl tauMin

theorem tauFloor_ge_signal (aDelta tauMin : Int) : aDelta <= tauFloor aDelta tauMin := by
  unfold tauFloor
  match (inferInstance : Decidable (tauMin <= aDelta)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl aDelta
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total tauMin aDelta with
    | Or.inl hle => exact False.elim (h hle)
    | Or.inr hge => exact hge

end WeaveFuseCusumIntegrity
