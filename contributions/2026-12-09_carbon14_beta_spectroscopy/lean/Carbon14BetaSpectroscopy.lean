/-
  arXiv:2612.10633 — Precision Beta-Spectroscopy with 14C Events of Borexino and JUNO
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace Carbon14BetaSpectroscopy

def kineticE (e m : Int) : Int := e - m
def screenedE (e v0 : Int) : Int := e - v0
def shapeFactor (a t : Int) : Int := 1 + a * t
def eventSum (rSig rBkg : Int) : Int := rSig + rBkg

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem phase_space_factor_nonneg (q t : Int) : 0 <= (q - t) * (q - t) :=
  sq_nonneg (q - t)

theorem phase_space_endpoint_zero (q : Int) : (q - q) * (q - q) = 0 := by
  rw [Int.sub_self q, Int.zero_mul]

theorem kinetic_recover_total (e m : Int) : kineticE e m + m = e := by
  unfold kineticE
  exact Int.sub_add_cancel e m

theorem kinetic_nonneg {e m : Int} (h : m <= e) : 0 <= kineticE e m :=
  Int.sub_nonneg.mpr h

theorem screened_le_unscreened {e v0 : Int} (hv : 0 <= v0) :
    screenedE e v0 <= e := by
  unfold screenedE
  have ha := Int.add_le_add_left hv (e - v0)
  rw [Int.add_zero, Int.sub_add_cancel e v0] at ha
  exact ha

theorem shape_factor_at_zero (a : Int) : shapeFactor a 0 = 1 := by
  unfold shapeFactor
  rw [Int.mul_zero a, Int.add_zero]

theorem shape_factor_diff_linear (a t1 t2 : Int) :
    shapeFactor a t2 - shapeFactor a t1 = a * (t2 - t1) := by
  unfold shapeFactor
  have h1 : (1 + a * t2) - (1 + a * t1) = (1 + a * t2) + -(1 + a * t1) := Int.sub_eq_add_neg
  rw [h1, Int.neg_add, Int.add_assoc 1 (a * t2) (-1 + -(a * t1))]
  rw [Int.add_comm (a * t2) (-1 + -(a * t1)), ← Int.add_assoc 1 (-1 + -(a * t1)) (a * t2)]
  rw [← Int.add_assoc 1 (-1) (-(a * t1)), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (-(a * t1)) (a * t2), Int.mul_sub a t2 t1]
  exact (Int.sub_eq_add_neg).symm

theorem shape_factor_monotone {a t1 t2 : Int} (ha : 0 <= a) (ht : t1 <= t2) :
    shapeFactor a t1 <= shapeFactor a t2 := by
  unfold shapeFactor
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht ha) 1

theorem event_sum_ge_sig {rSig rBkg : Int} (hb : 0 <= rBkg) :
    rSig <= eventSum rSig rBkg := Int.le_add_of_nonneg_right hb

theorem event_sum_comm (rSig rBkg : Int) :
    eventSum rSig rBkg = eventSum rBkg rSig := Int.add_comm rSig rBkg

theorem weak_mag_m1_gamma_nonneg {alpha e3 m1Sq : Int} (ha : 0 <= alpha) (he : 0 <= e3) (hm : 0 <= m1Sq) :
    0 <= alpha * e3 * m1Sq := Int.mul_nonneg (Int.mul_nonneg ha he) hm

theorem electron_mass_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem q_endpoint_margin {t q : Int} (h : t <= q) : 0 <= q - t :=
  Int.sub_nonneg.mpr h

theorem fermi_func_monotone_scale {f s1 s2 : Int} (hf : 0 <= f) (hs : s1 <= s2) :
    f * s1 <= f * s2 := Int.mul_le_mul_of_nonneg_left hs hf

theorem rad_corr_shift (c1 c2 r : Int) : (c1 + r) - (c2 + r) = c1 - c2 := by
  have ha : (c1 + r) - (c2 + r) = (c1 + r) + -(c2 + r) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 r (-c2 + -r)]
  rw [Int.add_comm (-c2) (-r), ← Int.add_assoc r (-r) (-c2), Int.add_right_neg, Int.zero_add]

theorem pileup_rate_monotone {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

theorem nuclear_charge_zd_pos {z : Int} (hz : 1 <= z) : 0 < z :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hz

theorem bessel_energy_symm (e : Int) : (-e) * (-e) = e * e := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem juno_scintillator_threshold {eTh eObs : Int} (h : eTh <= eObs) :
    0 <= eObs - eTh := Int.sub_nonneg.mpr h

theorem c14_spectrum_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

end Carbon14BetaSpectroscopy
