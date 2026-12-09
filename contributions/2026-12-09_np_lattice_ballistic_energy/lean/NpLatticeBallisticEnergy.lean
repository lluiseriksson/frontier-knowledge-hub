/-
  arXiv:2612.10759 — NP-Symmetric Ballistic Lattice Hamiltonian & Parity Coupling Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NpLatticeBallisticEnergy

def sq (x : Int) : Int := x * x
def kin2 (p1 p2 : Int) : Int := sq p1 + sq p2
def harm2 (q1 q2 q3 : Int) : Int := sq (q2 - q1) + sq (q3 - q2)
def ham2 (p1 p2 q1 q2 q3 : Int) : Int := kin2 p1 p2 + harm2 q1 q2 q3
def npDiff (odd : Bool) (qa qb : Int) : Int := if odd then qa + qb else qa - qb
def altCoeff (odd : Bool) : Int := if odd then 1 else 0

private theorem sq_nonneg_int (x : Int) : 0 <= sq x := by
  unfold sq
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem sq_neg (x : Int) : sq (-x) = sq x := by
  unfold sq
  rw [Int.neg_mul_neg]

private theorem shift_diff_cancel (a b c : Int) : (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-b) (-c)]
  rw [Int.add_assoc a c (-c + -b), ← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem kin2_nonneg (p1 p2 : Int) : 0 <= kin2 p1 p2 :=
  Int.add_nonneg (sq_nonneg_int p1) (sq_nonneg_int p2)

theorem harm2_nonneg (q1 q2 q3 : Int) : 0 <= harm2 q1 q2 q3 :=
  Int.add_nonneg (sq_nonneg_int (q2 - q1)) (sq_nonneg_int (q3 - q2))

theorem ham2_nonneg (p1 p2 q1 q2 q3 : Int) : 0 <= ham2 p1 p2 q1 q2 q3 :=
  Int.add_nonneg (kin2_nonneg p1 p2) (harm2_nonneg q1 q2 q3)

theorem ham2_ge_kin2 (p1 p2 q1 q2 q3 : Int) : kin2 p1 p2 <= ham2 p1 p2 q1 q2 q3 :=
  Int.le_add_of_nonneg_right (harm2_nonneg q1 q2 q3)

theorem ham2_ge_harm2 (p1 p2 q1 q2 q3 : Int) : harm2 q1 q2 q3 <= ham2 p1 p2 q1 q2 q3 :=
  Int.le_add_of_nonneg_left (kin2_nonneg p1 p2)

theorem harm2_translation_invariant (q1 q2 q3 c : Int) :
    harm2 (q1 + c) (q2 + c) (q3 + c) = harm2 q1 q2 q3 := by
  unfold harm2
  rw [shift_diff_cancel q2 q1 c, shift_diff_cancel q3 q2 c]

theorem ham2_translation_invariant (p1 p2 q1 q2 q3 c : Int) :
    ham2 p1 p2 (q1 + c) (q2 + c) (q3 + c) = ham2 p1 p2 q1 q2 q3 := by
  unfold ham2
  rw [harm2_translation_invariant]

theorem kin2_parity (p1 p2 : Int) : kin2 (-p1) (-p2) = kin2 p1 p2 := by
  unfold kin2
  rw [sq_neg p1, sq_neg p2]

theorem harm2_parity (q1 q2 q3 : Int) : harm2 (-q1) (-q2) (-q3) = harm2 q1 q2 q3 := by
  unfold harm2
  have h1 : -q2 - -q1 = -(q2 - q1) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.add_comm q1 (-q2)]
  have h2 : -q3 - -q2 = -(q3 - q2) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.add_comm q2 (-q3)]
  rw [h1, h2, sq_neg (q2 - q1), sq_neg (q3 - q2)]

theorem ham2_parity (p1 p2 q1 q2 q3 : Int) :
    ham2 (-p1) (-p2) (-q1) (-q2) (-q3) = ham2 p1 p2 q1 q2 q3 := by
  unfold ham2
  rw [kin2_parity, harm2_parity]

theorem ham2_ground_state (c : Int) : ham2 0 0 c c c = 0 := by
  unfold ham2 kin2 harm2 sq
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem harm2_scale (k q1 q2 q3 : Int) :
    harm2 (k * q1) (k * q2) (k * q3) = (k * k) * harm2 q1 q2 q3 := by
  unfold harm2 sq
  rw [← Int.mul_sub k q2 q1, ← Int.mul_sub k q3 q2]
  have hs : ∀ d : Int, (k * d) * (k * d) = (k * k) * (d * d) := by
    intro d
    rw [Int.mul_assoc k d (k * d), Int.mul_comm d (k * d), Int.mul_assoc k d d, ← Int.mul_assoc k k (d * d)]
  rw [hs (q2 - q1), hs (q3 - q2), Int.mul_add]

theorem kin2_scale (k p1 p2 : Int) :
    kin2 (k * p1) (k * p2) = (k * k) * kin2 p1 p2 := by
  unfold kin2 sq
  have hs : ∀ p : Int, (k * p) * (k * p) = (k * k) * (p * p) := by
    intro p
    rw [Int.mul_assoc k p (k * p), Int.mul_comm p (k * p), Int.mul_assoc k p p, ← Int.mul_assoc k k (p * p)]
  rw [hs p1, hs p2, Int.mul_add]

theorem ham2_scale (k p1 p2 q1 q2 q3 : Int) :
    ham2 (k * p1) (k * p2) (k * q1) (k * q2) (k * q3) =
      (k * k) * ham2 p1 p2 q1 q2 q3 := by
  unfold ham2
  rw [kin2_scale, harm2_scale, Int.mul_add]

theorem alt_coeff_bounds (odd : Bool) : 0 <= altCoeff odd /\ altCoeff odd <= 1 := by
  cases odd <;> decide

theorem np_diff_odd (qa qb : Int) : npDiff true qa qb = qa + qb := rfl

theorem np_diff_even (qa qb : Int) : npDiff false qa qb = qa - qb := rfl

theorem np_diff_parity_neg (odd : Bool) (qa qb : Int) :
    npDiff odd (-qa) (-qb) = -(npDiff odd qa qb) := by
  cases odd
  · have h0 : npDiff false (-qa) (-qb) = -qa - -qb := rfl
    have h1 : npDiff false qa qb = qa - qb := rfl
    rw [h0, h1, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.add_comm qb (-qa)]
  · have h0 : npDiff true (-qa) (-qb) = -qa + -qb := rfl
    have h1 : npDiff true qa qb = qa + qb := rfl
    rw [h0, h1, ← Int.neg_add]

theorem np_diff_sq_parity (odd : Bool) (qa qb : Int) :
    sq (npDiff odd (-qa) (-qb)) = sq (npDiff odd qa qb) := by
  rw [np_diff_parity_neg, sq_neg]

theorem np_diff_cubic_parity (odd : Bool) (qa qb : Int) :
    npDiff odd (-qa) (-qb) * npDiff odd (-qa) (-qb) * npDiff odd (-qa) (-qb) =
      -(npDiff odd qa qb * npDiff odd qa qb * npDiff odd qa qb) := by
  rw [np_diff_parity_neg]
  rw [Int.neg_mul_neg, Int.mul_neg]

end NpLatticeBallisticEnergy
