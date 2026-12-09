/-
  arXiv:2612.10861 — Single-Qudit Sequential Depolarizing Contraction & Simplex Conservation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace QuditDepolarizingSecretSharing

def retainPow (q : Int) (hops : Nat) : Int :=
  match hops with
  | 0 => 1
  | k + 1 => q * retainPow q k

def mixStep (q x invD : Int) : Int := q * x + (1 - q) * invD

def weightSum (q : Int) (hops : Nat) : Int := retainPow q hops + (1 - retainPow q hops)

def quditProbScaled (d : Int) : Int := d

theorem retainPow_zero (q : Int) : retainPow q 0 = 1 := rfl

theorem retainPow_succ (q : Int) (hops : Nat) : retainPow q (hops + 1) = q * retainPow q hops := rfl

theorem retainPow_one (hops : Nat) : retainPow 1 hops = 1 := by
  induction hops with
  | zero => rfl
  | succ k ih => rw [retainPow_succ, Int.one_mul, ih]

theorem retainPow_nonneg {q : Int} (hq : 0 <= q) (hops : Nat) : 0 <= retainPow q hops := by
  induction hops with
  | zero => exact (by decide : (0 : Int) <= 1)
  | succ k ih => exact Int.mul_nonneg hq ih

theorem retainPow_pos {q : Int} (hq : 0 < q) (hops : Nat) : 0 < retainPow q hops := by
  induction hops with
  | zero => exact (by decide : (0 : Int) < 1)
  | succ k ih => exact Int.mul_pos hq ih

theorem retainPow_le_one {q : Int} (h0 : 0 <= q) (h1 : q <= 1) (hops : Nat) :
    retainPow q hops <= 1 := by
  induction hops with
  | zero => exact Int.le_refl 1
  | succ k ih =>
    have hmul := Int.mul_le_mul h1 ih (retainPow_nonneg h0 k) (by decide : (0 : Int) <= 1)
    rw [Int.one_mul] at hmul
    exact hmul

theorem retainPow_antitone_step {q : Int} (h0 : 0 <= q) (h1 : q <= 1) (hops : Nat) :
    retainPow q (hops + 1) <= retainPow q hops := by
  rw [retainPow_succ]
  have hp := retainPow_nonneg h0 hops
  have hm := Int.mul_le_mul_of_nonneg_right h1 hp
  rw [Int.one_mul] at hm
  exact hm

theorem retainPow_antitone {q : Int} (h0 : 0 <= q) (h1 : q <= 1) {a b : Nat} (hab : a <= b) :
    retainPow q b <= retainPow q a := by
  induction hab with
  | refl => exact Int.le_refl (retainPow q a)
  | step _ ih => exact Int.le_trans (retainPow_antitone_step h0 h1 _) ih

theorem weightSum_conserved (q : Int) (hops : Nat) : weightSum q hops = 1 := by
  unfold weightSum
  rw [@Int.sub_eq_add_neg 1 (retainPow q hops), Int.add_comm 1 (-retainPow q hops)]
  rw [<- Int.add_assoc (retainPow q hops) (-retainPow q hops) 1, Int.add_right_neg, Int.zero_add]

theorem mixStep_gap_contraction (q x invD : Int) :
    mixStep q x invD - invD = q * (x - invD) := by
  unfold mixStep
  rw [Int.mul_sub q x invD, Int.sub_mul 1 q invD, Int.one_mul]
  rw [@Int.sub_eq_add_neg (q * x + (invD - q * invD)) invD, @Int.sub_eq_add_neg invD (q * invD)]
  rw [Int.add_assoc (q * x) (invD + -(q * invD)) (-invD), Int.add_assoc invD (-(q * invD)) (-invD)]
  rw [Int.add_comm (-(q * invD)) (-invD), <- Int.add_assoc invD (-invD) (-(q * invD))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (q * x) (q * invD)]

theorem mixStep_fixed_point (q invD : Int) : mixStep q invD invD = invD := by
  unfold mixStep
  rw [<- Int.add_mul q (1 - q) invD, @Int.sub_eq_add_neg 1 q]
  rw [Int.add_comm 1 (-q), <- Int.add_assoc q (-q) 1, Int.add_right_neg, Int.zero_add, Int.one_mul]

theorem mixStep_noiseless (x invD : Int) : mixStep 1 x invD = x := by
  unfold mixStep
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem mixStep_full_depol (x invD : Int) : mixStep 0 x invD = invD := by
  unfold mixStep
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem mixStep_ge_min {lo q x invD : Int} (h0 : 0 <= q) (h1 : q <= 1) (hx : lo <= x) (hd : lo <= invD) :
    lo <= mixStep q x invD := by
  unfold mixStep
  have h1q : 0 <= 1 - q := Int.sub_nonneg_of_le h1
  have hsum := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx h0) (Int.mul_le_mul_of_nonneg_left hd h1q)
  have hw : q + (1 - q) = 1 := by
    rw [@Int.sub_eq_add_neg 1 q, Int.add_comm 1 (-q), <- Int.add_assoc q (-q) 1, Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_mul q (1 - q) lo, hw, Int.one_mul] at hsum
  exact hsum

theorem mixStep_le_max {hi q x invD : Int} (h0 : 0 <= q) (h1 : q <= 1) (hx : x <= hi) (hd : invD <= hi) :
    mixStep q x invD <= hi := by
  unfold mixStep
  have h1q : 0 <= 1 - q := Int.sub_nonneg_of_le h1
  have hsum := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx h0) (Int.mul_le_mul_of_nonneg_left hd h1q)
  have hw : q + (1 - q) = 1 := by
    rw [@Int.sub_eq_add_neg 1 q, Int.add_comm 1 (-q), <- Int.add_assoc q (-q) 1, Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_mul q (1 - q) hi, hw, Int.one_mul] at hsum
  exact hsum

theorem mixStep_mono_x {q x1 x2 invD : Int} (h0 : 0 <= q) (hx : x1 <= x2) :
    mixStep q x1 invD <= mixStep q x2 invD := by
  unfold mixStep
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hx h0) ((1 - q) * invD)

theorem mixStep_mono_invD {q x d1 d2 : Int} (h1 : q <= 1) (hd : d1 <= d2) :
    mixStep q x d1 <= mixStep q x d2 := by
  unfold mixStep
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hd (Int.sub_nonneg_of_le h1)) (q * x)

theorem retainPow_zero_q_succ (k : Nat) : retainPow 0 (k + 1) = 0 := by
  rw [retainPow_succ, Int.zero_mul]

theorem quditProbScaled_pos {d : Int} (hd : 0 < d) : 0 < quditProbScaled d := hd

theorem quditProbScaled_ge_two {d : Int} (hd : 2 <= d) : 2 <= quditProbScaled d := hd

end QuditDepolarizingSecretSharing
