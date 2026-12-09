/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10980
  Ozcan — Echo Distillation Temperature-Scaled KL & Cross-Entropy Objective Bounds
  (20 theorems, Init-only).
-/

namespace EchoDistillTempKlBound

def echoObj (nll temp kl : Int) : Int := nll + temp * temp * kl

def chi2Pair (p1 p2 q1 q2 : Int) : Int :=
  q2 * ((p1 - q1) * (p1 - q1)) + q1 * ((p2 - q2) * (p2 - q2))

def echoLinBound (x : Int) : Int := x - 1

theorem ed_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem echoObj_nonneg {nll temp kl : Int} (hn : 0 <= nll) (hk : 0 <= kl) :
    0 <= echoObj nll temp kl := by
  unfold echoObj
  exact Int.add_nonneg hn (Int.mul_nonneg (ed_sq_nonneg temp) hk)

theorem echoObj_ge_nll {nll temp kl : Int} (hk : 0 <= kl) :
    nll <= echoObj nll temp kl := by
  unfold echoObj
  have h := Int.add_le_add_left (Int.mul_nonneg (ed_sq_nonneg temp) hk) nll
  rw [Int.add_zero] at h
  exact h

theorem echoObj_ge_klTerm {nll temp kl : Int} (hn : 0 <= nll) :
    temp * temp * kl <= echoObj nll temp kl := by
  unfold echoObj
  have h := Int.add_le_add_right hn (temp * temp * kl)
  rw [Int.zero_add] at h
  exact h

theorem echoObj_zero_kl (nll temp : Int) : echoObj nll temp 0 = nll := by
  unfold echoObj
  rw [Int.mul_zero, Int.add_zero]

theorem echoObj_zero_temp (nll kl : Int) : echoObj nll 0 kl = nll := by
  unfold echoObj
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem echoObj_temp_two (nll kl : Int) : echoObj nll 2 kl = nll + 4 * kl := rfl

theorem echoObj_even_temp (nll temp kl : Int) : echoObj nll (-temp) kl = echoObj nll temp kl := by
  unfold echoObj
  rw [Int.neg_mul_neg]

theorem echoObj_mono_nll {n1 n2 temp kl : Int} (hn : n1 <= n2) :
    echoObj n1 temp kl <= echoObj n2 temp kl :=
  Int.add_le_add_right hn (temp * temp * kl)

theorem echoObj_mono_kl {nll temp k1 k2 : Int} (hk : k1 <= k2) :
    echoObj nll temp k1 <= echoObj nll temp k2 := by
  unfold echoObj
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hk (ed_sq_nonneg temp)) nll

theorem echoObj_mono_absTemp {nll t1 t2 kl : Int} (ht : t1 * t1 <= t2 * t2) (hk : 0 <= kl) :
    echoObj nll t1 kl <= echoObj nll t2 kl := by
  unfold echoObj
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ht hk) nll

theorem echoObj_scale_loss (c nll temp kl : Int) :
    echoObj (c * nll) temp (c * kl) = c * echoObj nll temp kl := by
  unfold echoObj
  rw [<- Int.mul_assoc (temp * temp) c kl, Int.mul_comm (temp * temp) c, Int.mul_assoc c (temp * temp) kl]
  rw [<- Int.mul_add c nll (temp * temp * kl)]

theorem chi2Pair_nonneg {p1 p2 q1 q2 : Int} (hq1 : 0 <= q1) (hq2 : 0 <= q2) :
    0 <= chi2Pair p1 p2 q1 q2 := by
  unfold chi2Pair
  exact Int.add_nonneg (Int.mul_nonneg hq2 (ed_sq_nonneg _)) (Int.mul_nonneg hq1 (ed_sq_nonneg _))

theorem chi2Pair_zero_match (p1 p2 : Int) : chi2Pair p1 p2 p1 p2 = 0 := by
  unfold chi2Pair
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.mul_zero, Int.mul_zero p1, Int.add_zero]

theorem chi2Pair_swap (p1 p2 q1 q2 : Int) : chi2Pair p2 p1 q2 q1 = chi2Pair p1 p2 q1 q2 := by
  unfold chi2Pair
  exact Int.add_comm (q1 * ((p2 - q2) * (p2 - q2))) (q2 * ((p1 - q1) * (p1 - q1)))

theorem chi2Pair_scale (c p1 p2 q1 q2 : Int) :
    chi2Pair (c * p1) (c * p2) (c * q1) (c * q2) = c * c * c * chi2Pair p1 p2 q1 q2 := by
  unfold chi2Pair
  have hs : forall a b : Int, (c * a - c * b) * (c * a - c * b) = c * c * ((a - b) * (a - b)) := by
    intro a b
    rw [<- Int.mul_sub c a b]
    rw [Int.mul_assoc c (a - b) _, Int.mul_comm (a - b) (c * _), Int.mul_assoc c _ _, <- Int.mul_assoc c c _]
  rw [hs p1 q1, hs p2 q2]
  have hm : forall q z : Int, (c * q) * (c * c * z) = c * c * c * (q * z) := by
    intro q z
    rw [Int.mul_assoc c q (c * c * z), Int.mul_comm q (c * c * z), Int.mul_assoc (c * c) z q]
    rw [Int.mul_comm z q, <- Int.mul_assoc c (c * c) (q * z), <- Int.mul_assoc c c c]
  rw [hm q2 _, hm q1 _, <- Int.mul_add (c * c * c) _ _]

theorem chi2Pair_prob_eq {p1 p2 q1 q2 : Int} (h : p1 + p2 = q1 + q2) :
    (p1 - q1) + (p2 - q2) = 0 := by
  rw [@Int.sub_eq_add_neg p1 q1, @Int.sub_eq_add_neg p2 q2]
  rw [Int.add_assoc p1 (-q1) (p2 + -q2), Int.add_comm (-q1) (p2 + -q2)]
  rw [Int.add_assoc p2 (-q2) (-q1), Int.add_comm (-q2) (-q1), <- Int.add_assoc p1 p2 (-q1 + -q2)]
  rw [h, <- @Int.neg_add q1 q2, Int.add_right_neg]

theorem echoLinBound_zero : echoLinBound 1 = 0 := rfl

theorem echoLinBound_mono {x y : Int} (h : x <= y) : echoLinBound x <= echoLinBound y :=
  Int.sub_le_sub_right h 1

theorem echoLinBound_nonneg {x : Int} (h : 1 <= x) : 0 <= echoLinBound x :=
  Int.sub_nonneg_of_le h

end EchoDistillTempKlBound
