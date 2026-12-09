/-
  arXiv:2612.10758 — Kerr Spinoptics Asymmetry & Partial-Wave Weight Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace KerrSpinopticsShadowArea

def sigAsym2 (sP sM : Int) : Int := sP - sM
def sigAvg2 (sP sM : Int) : Int := sP + sM
def weightNum (ell chi x : Int) : Int :=
  (2 * ell + 1) * ((ell * ell) * ((ell + 1) * (ell + 1)) + 2 * (chi * x))
def weightDen (ell : Int) : Int := (ell * ell) * ((ell + 1) * (ell + 1))

theorem avg_plus_asym (sP sM : Int) : sigAvg2 sP sM + sigAsym2 sP sM = sP + sP := by
  unfold sigAvg2 sigAsym2
  rw [Int.sub_eq_add_neg, Int.add_assoc sP sM (sP + -sM), Int.add_comm sM (sP + -sM)]
  rw [Int.add_assoc sP (-sM) sM, Int.add_left_neg, Int.add_zero]

theorem avg_minus_asym (sP sM : Int) : sigAvg2 sP sM - sigAsym2 sP sM = sM + sM := by
  unfold sigAvg2 sigAsym2
  rw [Int.sub_eq_add_neg, Int.neg_sub, Int.sub_eq_add_neg]
  rw [Int.add_assoc sP sM (sM + -sP), Int.add_comm sM (sM + -sP), Int.add_assoc sM (-sP) sM]
  rw [Int.add_comm (-sP) sM, ← Int.add_assoc sM sM (-sP), ← Int.add_assoc sP (sM + sM) (-sP)]
  rw [Int.add_comm sP (sM + sM), Int.add_assoc (sM + sM) sP (-sP), Int.add_right_neg, Int.add_zero]

theorem asym_neg_of_swap (sP sM : Int) : sigAsym2 sM sP = -(sigAsym2 sP sM) := by
  unfold sigAsym2
  rw [Int.neg_sub]

theorem asym_eq_zero_of_symm (s : Int) : sigAsym2 s s = 0 := by
  unfold sigAsym2
  exact Int.sub_self s

theorem avg_comm (sP sM : Int) : sigAvg2 sP sM = sigAvg2 sM sP :=
  Int.add_comm sP sM

theorem asym_le_avg {sP sM : Int} (hm : 0 <= sM) : sigAsym2 sP sM <= sigAvg2 sP sM := by
  unfold sigAsym2 sigAvg2
  have hd : 0 <= (sP + sM) - (sP - sM) := by
    have hs1 : (sP + sM) - (sP - sM) = (sP + sM) + -(sP - sM) := Int.sub_eq_add_neg
    have hs2 : sM - sP = sM + -sP := Int.sub_eq_add_neg
    rw [hs1, Int.neg_sub, hs2]
    rw [Int.add_assoc sP sM (sM + -sP), Int.add_comm sM (sM + -sP), Int.add_assoc sM (-sP) sM]
    rw [Int.add_comm (-sP) sM, ← Int.add_assoc sM sM (-sP), ← Int.add_assoc sP (sM + sM) (-sP)]
    rw [Int.add_comm sP (sM + sM), Int.add_assoc (sM + sM) sP (-sP), Int.add_right_neg, Int.add_zero]
    exact Int.add_nonneg hm hm
  exact Int.sub_nonneg.mp hd

theorem avg_nonneg {sP sM : Int} (hp : 0 <= sP) (hm : 0 <= sM) : 0 <= sigAvg2 sP sM :=
  Int.add_nonneg hp hm

theorem asym_monotone_plus {sP1 sP2 sM : Int} (h : sP1 <= sP2) :
    sigAsym2 sP1 sM <= sigAsym2 sP2 sM :=
  Int.sub_le_sub_right h sM

theorem asym_antitone_minus {sP sM1 sM2 : Int} (h : sM1 <= sM2) :
    sigAsym2 sP sM2 <= sigAsym2 sP sM1 :=
  Int.sub_le_sub_left h sP

theorem asym_nonneg_of_le {sP sM : Int} (h : sM <= sP) : 0 <= sigAsym2 sP sM :=
  Int.sub_nonneg.mpr h

theorem weight_den_nonneg (ell : Int) : 0 <= weightDen ell := by
  unfold weightDen
  have sq1 : 0 <= ell * ell := by
    rcases Int.le_total 0 ell with a | a
    · exact Int.mul_nonneg a a
    · have := Int.mul_nonneg (Int.neg_nonneg.mpr a) (Int.neg_nonneg.mpr a)
      rw [Int.neg_mul_neg] at this; exact this
  have sq2 : 0 <= (ell + 1) * (ell + 1) := by
    rcases Int.le_total 0 (ell + 1) with b | b
    · exact Int.mul_nonneg b b
    · have := Int.mul_nonneg (Int.neg_nonneg.mpr b) (Int.neg_nonneg.mpr b)
      rw [Int.neg_mul_neg] at this; exact this
  exact Int.mul_nonneg sq1 sq2

theorem weight_den_pos {ell : Int} (h : 1 <= ell) : 0 < weightDen ell := by
  unfold weightDen
  have epos : 0 < ell := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h
  have e1pos : 0 < ell + 1 := Int.add_pos_of_pos_of_nonneg epos (by decide : (0 : Int) <= 1)
  exact Int.mul_pos (Int.mul_pos epos epos) (Int.mul_pos e1pos e1pos)

theorem weight_num_zero_spin (ell x : Int) :
    weightNum ell 0 x = (2 * ell + 1) * weightDen ell := by
  unfold weightNum weightDen
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem weight_num_excess (ell chi x : Int) :
    weightNum ell chi x - (2 * ell + 1) * weightDen ell =
      (2 * ell + 1) * (2 * (chi * x)) := by
  unfold weightNum weightDen
  rw [Int.mul_add (2 * ell + 1) (ell * ell * ((ell + 1) * (ell + 1))) (2 * (chi * x))]
  rw [Int.add_comm ((2 * ell + 1) * (ell * ell * ((ell + 1) * (ell + 1)))) ((2 * ell + 1) * (2 * (chi * x)))]
  exact Int.add_sub_cancel ((2 * ell + 1) * (2 * (chi * x))) ((2 * ell + 1) * (ell * ell * ((ell + 1) * (ell + 1))))

theorem weight_num_ge_schwarzschild {ell chi x : Int} (hl : 0 <= ell) (hchi : 0 <= chi) (hx : 0 <= x) :
    (2 * ell + 1) * weightDen ell <= weightNum ell chi x := by
  have hd : 0 <= weightNum ell chi x - (2 * ell + 1) * weightDen ell := by
    rw [weight_num_excess]
    have h2l : 0 <= 2 * ell + 1 :=
      Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hl) (by decide : (0 : Int) <= 1)
    exact Int.mul_nonneg h2l (Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg hchi hx))
  exact Int.sub_nonneg.mp hd

theorem weight_num_monotone_chi {ell chi1 chi2 x : Int}
    (hl : 0 <= ell) (hx : 0 <= x) (hc : chi1 <= chi2) :
    weightNum ell chi1 x <= weightNum ell chi2 x := by
  unfold weightNum
  have h2l : 0 <= 2 * ell + 1 :=
    Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hl) (by decide : (0 : Int) <= 1)
  have hmx : chi1 * x <= chi2 * x := Int.mul_le_mul_of_nonneg_right hc hx
  have hm2 : 2 * (chi1 * x) <= 2 * (chi2 * x) := Int.mul_le_mul_of_nonneg_left hmx (by decide : (0 : Int) <= 2)
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hm2 (ell * ell * ((ell + 1) * (ell + 1)))) h2l

theorem weight_num_dipole_at_one (chi x : Int) :
    weightNum 1 chi x = 3 * (4 + 2 * (chi * x)) := rfl

theorem inclination_bound_upper {c m : Int} (hc : c <= 1) (hm : 0 <= m) : c * m <= m := by
  have h := Int.mul_le_mul_of_nonneg_right hc hm
  rw [Int.one_mul] at h
  exact h

theorem inclination_bound_lower {c m : Int} (hc : -1 <= c) (hm : 0 <= m) : -m <= c * m := by
  have h := Int.mul_le_mul_of_nonneg_right hc hm
  rw [Int.neg_mul, Int.one_mul] at h
  exact h

theorem inclination_zero_equator (m : Int) : (0 : Int) * m = 0 := Int.zero_mul m

end KerrSpinopticsShadowArea
