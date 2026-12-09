/-
  arXiv:2612.10425 — Neutral pion mass and sigma spectrum with quark AMM
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LandauAnomalousMagMoment

def landauSq (m n bf : Int) : Int := m * m + 2 * n * bf
def spinSplitSum (r a : Int) : Int := (r - a) + (r + a)
def regulatorDenom (lam2 x2 : Int) : Int := lam2 + x2

theorem landau_sq_nonneg (m : Int) {n bf : Int} (hn : 0 <= n) (hb : 0 <= bf) :
    0 <= landauSq m n bf := by
  unfold landauSq
  have msq : 0 <= m * m := by
    rcases Int.le_total 0 m with h | h
    · exact Int.mul_nonneg h h
    · have hneg : 0 <= -m := Int.neg_nonneg_of_nonpos h
      have hs : m * m = (-m) * (-m) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg msq (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hn) hb)

theorem spin_split_center (r a : Int) : spinSplitSum r a = 2 * r := by
  unfold spinSplitSum
  rw [Int.sub_eq_add_neg, Int.add_assoc r (-a) (r + a), Int.add_comm r a]
  rw [← Int.add_assoc (-a) a r, Int.add_left_neg, Int.zero_add]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem spin_split_gap (r a : Int) : (r + a) - (r - a) = 2 * a := by
  have s1 : r - a = r + -a := Int.sub_eq_add_neg
  have s2 : (r + a) - (r + -a) = (r + a) + -(r + -a) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg a]
  rw [Int.add_assoc r a (-r + a), Int.add_comm a (-r + a), Int.add_assoc (-r) a a]
  rw [← Int.add_assoc r (-r) (a + a), Int.add_right_neg, Int.zero_add]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem regulator_denom_pos {lam2 x2 : Int} (hl : 0 < lam2) (hx : 0 <= x2) :
    0 < regulatorDenom lam2 x2 :=
  Int.lt_of_lt_of_le hl (Int.le_add_of_nonneg_right hx)

theorem lll_zero_field_gap (m : Int) : landauSq m 0 0 = m * m := by
  unfold landauSq
  rw [Int.mul_zero, Int.add_zero]

theorem amm_coeff_nonneg {v2 sig2 bf : Int} (hv : 0 <= v2) (hs : 0 <= sig2) (hb : 0 <= bf) :
    0 <= v2 * sig2 * bf := Int.mul_nonneg (Int.mul_nonneg hv hs) hb

theorem quark_flavor_pos {nf : Int} (hn : 1 <= nf) : 0 < nf :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem magnetic_shift_invar (e1 e2 c : Int) : (e1 + c) - (e2 + c) = e1 - e2 := by
  have ha : (e1 + c) - (e2 + c) = (e1 + c) + -(e2 + c) := Int.sub_eq_add_neg
  have hb : e1 - e2 = e1 + -e2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc e1 c (-e2 + -c)]
  rw [Int.add_comm (-e2) (-c), ← Int.add_assoc c (-c) (-e2), Int.add_right_neg, Int.zero_add]

theorem dirac_mass_sq_even (m : Int) : (-m) * (-m) = m * m := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem landau_level_step {n : Int} (hn : 0 <= n) : 0 < n + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hn)

theorem chiral_condensate_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem njl_coupling_scale {g1 g2 w : Int} (hg : g1 <= g2) (hw : 0 <= w) :
    g1 * w <= g2 * w := Int.mul_le_mul_of_nonneg_right hg hw

theorem zero_mag_field_split (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem pion_mass_pos {mp : Int} (hm : 1 <= mp) : 0 < mp * mp := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm
  exact Int.mul_pos hp hp

theorem spin_sign_cancel (s : Int) : s + -s = 0 := Int.add_right_neg s

theorem cutoff_scale_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem vacuum_energy_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem mass_gap_strict {m1 m2 : Int} (h : m1 < m2) : 0 < m2 - m1 := Int.sub_pos.mpr h

theorem magnetic_energy_add {e1 e2 : Int} (h1 : 0 < e1) (h2 : 0 < e2) : 0 < e1 + e2 :=
  Int.add_pos h1 h2

theorem chiral_spectrum_chain {m1 m2 cap : Int} (h1 : m1 <= m2) (h2 : m2 <= cap) :
    m1 <= cap := Int.le_trans h1 h2

end LandauAnomalousMagMoment
