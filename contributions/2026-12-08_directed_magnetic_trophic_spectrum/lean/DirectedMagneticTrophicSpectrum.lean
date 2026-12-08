/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11515
  D'Antonio & Manias — Normalized Magnetic Spectra & Trophic Incoherence
  (20 theorems, Init-only).
-/

namespace DirectedMagneticTrophicSpectrum

def symNum (a b : Int) : Int := a + b

def trophicTerm (a hi hj : Int) : Int := a * ((hj - hi - 1) * (hj - hi - 1))

def edgePhaseGap (phi1 phi2 theta : Int) : Int := (phi1 - phi2 - theta) * (phi1 - phi2 - theta)

theorem dm_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem symNum_comm (a b : Int) : symNum a b = symNum b a :=
  Int.add_comm a b

theorem symNum_diag (a : Int) : symNum a a = 2 * a := by
  unfold symNum
  exact (Int.two_mul a).symm

theorem symNum_zero (a : Int) : symNum a 0 = a := Int.add_zero a

theorem symNum_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= symNum a b :=
  Int.add_nonneg ha hb

theorem symNum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    symNum a1 b1 <= symNum a2 b2 :=
  Int.add_le_add ha hb

theorem symNum_pair_conserve (a b : Int) :
    symNum a b + symNum b a = 2 * (a + b) := by
  unfold symNum
  rw [Int.add_comm b a]
  exact (Int.two_mul (a + b)).symm

theorem trophicTerm_nonneg {a : Int} (ha : 0 <= a) (hi hj : Int) :
    0 <= trophicTerm a hi hj :=
  Int.mul_nonneg ha (dm_sq_nonneg _)

theorem trophicTerm_zero_edge (hi hj : Int) : trophicTerm 0 hi hj = 0 :=
  Int.zero_mul _

theorem trophicTerm_exact_level (a hi : Int) : trophicTerm a hi (hi + 1) = 0 := by
  unfold trophicTerm
  rw [Int.add_comm hi 1, @Int.sub_eq_add_neg (1 + hi) hi, Int.add_assoc 1 hi (-hi), Int.add_right_neg, Int.add_zero, Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem trophicTerm_shift (a hi hj c : Int) :
    trophicTerm a (hi + c) (hj + c) = trophicTerm a hi hj := by
  unfold trophicTerm
  rw [Int.add_sub_add_right hj c hi]

theorem trophicTerm_mono_a {a1 a2 hi hj : Int} (ha : a1 <= a2) :
    trophicTerm a1 hi hj <= trophicTerm a2 hi hj :=
  Int.mul_le_mul_of_nonneg_right ha (dm_sq_nonneg _)

theorem trophic_cycle3_sum_nonneg (a12 a23 a31 h1 h2 h3 : Int)
    (ha1 : 0 <= a12) (ha2 : 0 <= a23) (ha3 : 0 <= a31) :
    0 <= trophicTerm a12 h1 h2 + trophicTerm a23 h2 h3 + trophicTerm a31 h3 h1 :=
  Int.add_nonneg (Int.add_nonneg (trophicTerm_nonneg ha1 h1 h2) (trophicTerm_nonneg ha2 h2 h3))
    (trophicTerm_nonneg ha3 h3 h1)

theorem edgePhaseGap_nonneg (phi1 phi2 theta : Int) :
    0 <= edgePhaseGap phi1 phi2 theta :=
  dm_sq_nonneg _

theorem edgePhaseGap_zero_at_theta (phi2 theta : Int) :
    edgePhaseGap (phi2 + theta) phi2 theta = 0 := by
  unfold edgePhaseGap
  rw [Int.add_comm phi2 theta, @Int.sub_eq_add_neg (theta + phi2) phi2, Int.add_assoc theta phi2 (-phi2), Int.add_right_neg, Int.add_zero, Int.sub_self, Int.mul_zero]

theorem edgePhaseGap_shift (phi1 phi2 theta c : Int) :
    edgePhaseGap (phi1 + c) (phi2 + c) theta = edgePhaseGap phi1 phi2 theta := by
  unfold edgePhaseGap
  rw [Int.add_sub_add_right phi1 c phi2]

theorem edgePhaseGap_zero_symm (phi : Int) : edgePhaseGap phi phi 0 = 0 := by
  unfold edgePhaseGap
  rw [Int.sub_self, Int.sub_zero, Int.mul_zero]

theorem symNum_sample : symNum 3 5 = 8 := rfl

theorem trophicTerm_sample : trophicTerm 2 1 3 = 2 := rfl

theorem edgePhaseGap_sample : edgePhaseGap 5 2 1 = 4 := rfl

end DirectedMagneticTrophicSpectrum
