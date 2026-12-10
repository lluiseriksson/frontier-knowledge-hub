-- FlowMatchingMaglevILC.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09942

namespace FlowMatchingMaglevILC

def archShape (s d : Int) : Int := s * (d - s)

def peakSlack4 (s d : Int) : Int := d * d - 4 * s * (d - s)

def parPos (s d : Int) : Int := 2 * s - d

def ilcCost (we wdu wdel e du del : Int) : Int :=
  we * (e * e) + wdu * (du * du) + wdel * (del * del)

def flowVarCleared (kap den sig : Int) : Int :=
  (den - kap) * (den - kap) * (sig * sig)

theorem peakSlack4_eq_square (s d : Int) :
    peakSlack4 s d = (d - 2 * s) * (d - 2 * s) := by
  dsimp [peakSlack4]
  have hr : (d - 2 * s) * (d - 2 * s) =
      d * d + 4 * s * s + -(4 * s * d) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hm1 : 2 * s * (2 * s) = 4 * s * s := by
      have c4 : (2 : Int) * 2 = 4 := rfl
      rw [← c4]
      ac_rfl
    have h4sd : 4 * s * d = d * (2 * s) + 2 * s * d := by
      have c4 : (4 : Int) = 2 + 2 := rfl
      rw [c4, Int.add_mul, Int.add_mul]
      ac_rfl
    rw [hm1, h4sd, Int.neg_add]
    ac_rfl
  have hl : d * d - 4 * s * (d - s) = d * d + 4 * s * s + -(4 * s * d) := by
    rw [Int.mul_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hl, hr]

theorem peakSlack4_nonneg (s d : Int) : 0 <= peakSlack4 s d := by
  rw [peakSlack4_eq_square]
  if h : 0 <= d - 2 * s then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (d - 2 * s) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (d - 2 * s) (d - 2 * s)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem archShape_max_bound (s d : Int) :
    4 * archShape s d <= d * d := by
  have hp := peakSlack4_nonneg s d
  dsimp [peakSlack4] at hp
  dsimp [archShape]
  rw [← Int.mul_assoc 4 s (d - s)]
  exact Int.sub_nonneg.mp hp

theorem archShape_symm (s d : Int) :
    archShape (d - s) d = archShape s d := by
  dsimp [archShape]
  have hd : d - (d - s) = s := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : d + (-d + s) = (d + -d) + s := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [hd, Int.mul_comm]

theorem archShape_at_zero (d : Int) : archShape 0 d = 0 := by
  dsimp [archShape]
  exact Int.zero_mul (d - 0)

theorem archShape_at_d (d : Int) : archShape d d = 0 := by
  dsimp [archShape]
  rw [Int.sub_self, Int.mul_zero]

theorem archShape_midpoint_2d (h : Int) :
    4 * archShape h (2 * h) = (2 * h) * (2 * h) := by
  dsimp [archShape]
  have h2 : 2 * h - h = h := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_sub_cancel]
  rw [h2]
  have c4 : (4 : Int) = 2 * 2 := rfl
  rw [c4]
  ac_rfl

theorem parPos_antisymm (s d : Int) :
    parPos (d - s) d = -parPos s d := by
  dsimp [parPos]
  rw [Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h2d : 2 * d + -d = d := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have ha : 2 * d + -(2 * s) + -d = (2 * d + -d) + -(2 * s) := by ac_rfl
  rw [ha, h2d, Int.add_comm]

theorem parPos_midpoint_zero (h : Int) : parPos h (2 * h) = 0 := by
  dsimp [parPos]
  exact Int.sub_self (2 * h)

theorem ilcCost_nonneg (we wdu wdel e du del : Int)
    (h1 : 0 <= we) (h2 : 0 <= wdu) (h3 : 0 <= wdel) :
    0 <= ilcCost we wdu wdel e du del := by
  dsimp [ilcCost]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg h1 (hsq e)) (Int.mul_nonneg h2 (hsq du)))
    (Int.mul_nonneg h3 (hsq del))

theorem ilcCost_zero (we wdu wdel : Int) :
    ilcCost we wdu wdel 0 0 0 = 0 := by
  dsimp [ilcCost]
  simp only [Int.mul_zero, Int.add_zero]

theorem ilcCost_even (we wdu wdel e du del : Int) :
    ilcCost we wdu wdel (-e) (-du) (-del) = ilcCost we wdu wdel e du del := by
  dsimp [ilcCost]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem ilcCost_monotone_we (w1 w2 wdu wdel e du del : Int) (hw : w1 <= w2) :
    ilcCost w1 wdu wdel e du del <= ilcCost w2 wdu wdel e du del := by
  dsimp [ilcCost]
  have he : 0 <= e * e := by
    if ht : 0 <= e then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - e := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg e e]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hw he) _) _

theorem flowVarCleared_nonneg (kap den sig : Int) :
    0 <= flowVarCleared kap den sig := by
  dsimp [flowVarCleared]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg (hsq (den - kap)) (hsq sig)

theorem flowVarCleared_at_one (den sig : Int) :
    flowVarCleared den den sig = 0 := by
  dsimp [flowVarCleared]
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem flowVarCleared_at_zero (den sig : Int) :
    flowVarCleared 0 den sig = (den * den) * (sig * sig) := by
  dsimp [flowVarCleared]
  rw [Int.sub_zero]

theorem flowVarCleared_antitone (k1 k2 den sig : Int)
    (hk1 : k1 <= k2) (hk2 : k2 <= den) :
    flowVarCleared k2 den sig <= flowVarCleared k1 den sig := by
  dsimp [flowVarCleared]
  have d2 : 0 <= den - k2 := Int.sub_nonneg.mpr hk2
  have dle : den - k2 <= den - k1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg hk1) den
  have d1 : 0 <= den - k1 := Int.le_trans d2 dle
  have sq_le : (den - k2) * (den - k2) <= (den - k1) * (den - k1) :=
    Int.mul_le_mul dle dle d2 d1
  have hs : 0 <= sig * sig := by
    if ht : 0 <= sig then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - sig := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg sig sig]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_le_mul_of_nonneg_right sq_le hs

theorem maglev_arch_peak_sample : 4 * archShape 1 2 = 4 := rfl

theorem maglev_parpos_ends : parPos 0 2 = -2 ∧ parPos 2 2 = 2 := by
  exact ⟨rfl, rfl⟩

theorem maglev_flow_midpoint_quarter : flowVarCleared 1 2 3 = 9 := rfl

end FlowMatchingMaglevILC
