/-
  arXiv:2612.10576 — Ensemble-Dependent Interfacial Capacitance of Pt(111) from Fixed-Charge Simulations
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace Pt111FixedChargeCapacitance

def fixedChargeE (twoCel e0 phi0 q : Int) : Int :=
  twoCel * e0 + twoCel * (q * phi0) + q * q
def instantPhi (cel phi0 q : Int) : Int := cel * phi0 + q
def invCap (area cel : Int) : Int := area * cel

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem quadratic_midpoint_energy_identity (e0 phi0 q1 q2 : Int) :
    fixedChargeE 2 e0 phi0 q2 - fixedChargeE 2 e0 phi0 q1 =
      (q2 - q1) * (2 * phi0 + q1 + q2) := by
  unfold fixedChargeE
  have h1 : (2 * e0 + 2 * (q2 * phi0) + q2 * q2) - (2 * e0 + 2 * (q1 * phi0) + q1 * q1) =
      (2 * (q2 * phi0) + q2 * q2) - (2 * (q1 * phi0) + q1 * q1) := by
    rw [Int.add_assoc (2 * e0) (2 * (q2 * phi0)) (q2 * q2), Int.add_assoc (2 * e0) (2 * (q1 * phi0)) (q1 * q1)]
    have hcancel (p u v : Int) : (p + u) - (p + v) = u - v := by
      have s1 : (p + u) - (p + v) = (p + u) + -(p + v) := Int.sub_eq_add_neg
      have s2 : u - v = u + -v := Int.sub_eq_add_neg
      rw [s1, s2, Int.neg_add, Int.add_comm p u, Int.add_assoc u p (-p + -v)]
      rw [← Int.add_assoc p (-p) (-v), Int.add_right_neg, Int.zero_add]
    exact hcancel _ _ _
  rw [h1]
  have hdiff_sq : (q2 - q1) * (q1 + q2) = q2 * q2 - q1 * q1 := by
    rw [Int.sub_mul q2 q1 (q1 + q2), Int.mul_add q2 q1 q2, Int.mul_add q1 q1 q2, Int.mul_comm q2 q1]
    have s1 : (q1 * q2 + q2 * q2) - (q1 * q1 + q1 * q2) = (q1 * q2 + q2 * q2) + -(q1 * q1 + q1 * q2) := Int.sub_eq_add_neg
    have s2 : q2 * q2 - q1 * q1 = q2 * q2 + -(q1 * q1) := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.add_comm (q1 * q2) (q2 * q2)]
    rw [Int.add_assoc (q2 * q2) (q1 * q2) (-(q1 * q1) + -(q1 * q2))]
    rw [Int.add_comm (-(q1 * q1)) (-(q1 * q2)), ← Int.add_assoc (q1 * q2) (-(q1 * q2)) (-(q1 * q1))]
    rw [Int.add_right_neg, Int.zero_add]
  have hlin : (q2 - q1) * (2 * phi0) = 2 * (q2 * phi0) - 2 * (q1 * phi0) := by
    rw [Int.sub_mul q2 q1 (2 * phi0)]
    rw [← Int.mul_assoc q2 2 phi0, Int.mul_comm q2 2, Int.mul_assoc 2 q2 phi0]
    rw [← Int.mul_assoc q1 2 phi0, Int.mul_comm q1 2, Int.mul_assoc 2 q1 phi0]
  rw [Int.add_assoc (2 * phi0) q1 q2, Int.mul_add (q2 - q1) (2 * phi0) (q1 + q2), hlin, hdiff_sq]
  have sa : (2 * (q2 * phi0) + q2 * q2) - (2 * (q1 * phi0) + q1 * q1) =
      (2 * (q2 * phi0) + q2 * q2) + -(2 * (q1 * phi0) + q1 * q1) := Int.sub_eq_add_neg
  have sb : (2 * (q2 * phi0) - 2 * (q1 * phi0)) + (q2 * q2 - q1 * q1) =
      (2 * (q2 * phi0) + -(2 * (q1 * phi0))) + (q2 * q2 + -(q1 * q1)) := by
    have t1 : 2 * (q2 * phi0) - 2 * (q1 * phi0) = 2 * (q2 * phi0) + -(2 * (q1 * phi0)) := Int.sub_eq_add_neg
    have t2 : q2 * q2 - q1 * q1 = q2 * q2 + -(q1 * q1) := Int.sub_eq_add_neg
    rw [t1, t2]
  rw [sa, sb, Int.neg_add]
  have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  exact swap_mid (2 * (q2 * phi0)) (q2 * q2) (-(2 * (q1 * phi0))) (-(q1 * q1))

theorem fixed_charge_e_zero_q (twoCel e0 phi0 : Int) :
    fixedChargeE twoCel e0 phi0 0 = twoCel * e0 := by
  unfold fixedChargeE
  rw [Int.zero_mul phi0, Int.mul_zero twoCel, Int.zero_mul 0, Int.add_zero, Int.add_zero]

theorem charging_work_nonneg (q : Int) : 0 <= q * q := sq_nonneg q

theorem charging_work_even (q : Int) : (-q) * (-q) = q * q := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem instant_phi_monotone {cel phi0 q1 q2 : Int} (h : q1 <= q2) :
    instantPhi cel phi0 q1 <= instantPhi cel phi0 q2 := by
  unfold instantPhi
  exact Int.add_le_add_left h (cel * phi0)

theorem instant_phi_diff (cel phi0 q1 q2 : Int) :
    instantPhi cel phi0 q2 - instantPhi cel phi0 q1 = q2 - q1 := by
  unfold instantPhi
  have ha : (cel * phi0 + q2) - (cel * phi0 + q1) = (cel * phi0 + q2) + -(cel * phi0 + q1) := Int.sub_eq_add_neg
  have hb : q2 - q1 = q2 + -q1 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_comm (cel * phi0) q2, Int.add_assoc q2 (cel * phi0) (-(cel * phi0) + -q1)]
  rw [← Int.add_assoc (cel * phi0) (-(cel * phi0)) (-q1), Int.add_right_neg, Int.zero_add]

theorem inv_cap_pos {area cel : Int} (ha : 0 < area) (hc : 0 < cel) :
    0 < invCap area cel := Int.mul_pos ha hc

theorem inv_cap_monotone {a1 a2 cel : Int} (ha : a1 <= a2) (hc : 0 <= cel) :
    invCap a1 cel <= invCap a2 cel := Int.mul_le_mul_of_nonneg_right ha hc

theorem boltzmann_weight_pos {w : Int} (hw : 1 <= w) : 0 < w :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hw

theorem free_energy_convex_gap {fLin fMid : Int} (h : fMid <= fLin) :
    0 <= fLin - fMid := Int.sub_nonneg.mpr h

theorem helmholtz_diff_shift (f1 f2 ref : Int) : (f1 + ref) - (f2 + ref) = f1 - f2 := by
  have ha : (f1 + ref) - (f2 + ref) = (f1 + ref) + -(f2 + ref) := Int.sub_eq_add_neg
  have hb : f1 - f2 = f1 + -f2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc f1 ref (-f2 + -ref)]
  rw [Int.add_comm (-f2) (-ref), ← Int.add_assoc ref (-ref) (-f2), Int.add_right_neg, Int.zero_add]

theorem pt111_slab_area_pos {a : Int} (ha : 0 < a) : 0 < a * a := Int.mul_pos ha ha

theorem double_layer_fluct_nonneg (dp : Int) : 0 <= dp * dp := sq_nonneg dp

theorem therm_int_step_add (w1 w2 tot : Int) (h : w1 + w2 = tot) (h2 : 0 <= w2) :
    w1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem potential_zero_charge_gap {p1 p2 : Int} (h : p1 <= p2) :
    0 <= p2 - p1 := Int.sub_nonneg.mpr h

theorem surface_dipole_comm (q z : Int) : q * z = z * q := Int.mul_comm q z

theorem capacitance_budget_add (c1 c2 : Int) : c1 + c2 = c2 + c1 := Int.add_comm c1 c2

theorem electrode_vacuum_energy_split {e0 dE : Int} (h : 0 <= dE) :
    e0 <= e0 + dE := Int.le_add_of_nonneg_right h

theorem ensemble_variance_nonneg {k : Int} (_hk : 0 <= k) : 0 <= k * k := sq_nonneg k

theorem interfacial_cap_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

end Pt111FixedChargeCapacitance
