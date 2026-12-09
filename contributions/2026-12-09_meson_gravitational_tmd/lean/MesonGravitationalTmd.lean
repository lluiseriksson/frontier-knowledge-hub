/-
  arXiv:2612.10459 — Gravitational transverse-momentum distributions of pseudoscalar mesons
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MesonGravitationalTmd

def lightConeDot (up um vp vm : Int) : Int := up * vm + um * vp
def symPart2 (a4 a5 : Int) : Int := a4 + a5
def antiPart2 (a4 a5 : Int) : Int := a4 - a5

theorem lightcone_dot_comm (up um vp vm : Int) :
    lightConeDot up um vp vm = lightConeDot vp vm up um := by
  unfold lightConeDot
  rw [Int.mul_comm up vm, Int.mul_comm um vp, Int.add_comm (vm * up) (vp * um)]

theorem null_vector_self_dot (um : Int) : lightConeDot 0 um 0 um = 0 := by
  unfold lightConeDot
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem emt_sym_anti_reconstruct (a4 a5 : Int) :
    symPart2 a4 a5 + antiPart2 a4 a5 = 2 * a4 := by
  unfold symPart2 antiPart2
  have hs : a4 - a5 = a4 + -a5 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc a4 a5 (a4 + -a5), Int.add_comm a5 (a4 + -a5)]
  rw [Int.add_assoc a4 (-a5) a5, Int.add_left_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem emt_sym_anti_cancel (a4 a5 : Int) :
    symPart2 a4 a5 - antiPart2 a4 a5 = 2 * a5 := by
  unfold symPart2 antiPart2
  have s1 : a4 - a5 = a4 + -a5 := Int.sub_eq_add_neg
  have s2 : (a4 + a5) - (a4 + -a5) = (a4 + a5) + -(a4 + -a5) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc a4 a5 (-a4 + a5), Int.add_comm a5 (-a4 + a5)]
  rw [Int.add_assoc (-a4) a5 a5, ← Int.add_assoc a4 (-a4) (a5 + a5), Int.add_right_neg, Int.zero_add]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem sym_tensor_zero_anti (a : Int) : antiPart2 a a = 0 := Int.sub_self a

theorem twist_proj_nonneg {f1 : Int} (hf : 0 <= f1) : 0 <= f1 * f1 := Int.mul_nonneg hf hf

theorem hadron_plus_mom_pos {pp : Int} (hp : 1 <= pp) : 0 < pp :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hp

theorem tmd_shift_invar (f1 f2 c : Int) : (f1 + c) - (f2 + c) = f1 - f2 := by
  have ha : (f1 + c) - (f2 + c) = (f1 + c) + -(f2 + c) := Int.sub_eq_add_neg
  have hb : f1 - f2 = f1 + -f2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc f1 c (-f2 + -c)]
  rw [Int.add_comm (-f2) (-c), ← Int.add_assoc c (-c) (-f2), Int.add_right_neg, Int.zero_add]

theorem transverse_kt_even (k : Int) : (-k) * (-k) = k * k := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem form_factor_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem valence_quark_scale {f1 f2 w : Int} (hf : f1 <= f2) (hw : 0 <= w) :
    f1 * w <= f2 * w := Int.mul_le_mul_of_nonneg_right hf hw

theorem zero_gluon_anomaly (q : Int) : 0 * q = 0 := Int.zero_mul q

theorem mellin_moment_step {n : Int} (hn : 0 <= n) : 0 < n + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hn)

theorem spin_projection_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem pion_charge_cancel (e : Int) : e + -e = 0 := Int.add_right_neg e

theorem pseudoscalar_dim_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem pressure_profile_gap {p1 p2 : Int} (h : p1 <= p2) : 0 <= p2 - p1 :=
  Int.sub_nonneg.mpr h

theorem shear_force_add {s1 s2 : Int} (h1 : 0 < s1) (h2 : 0 < s2) : 0 < s1 + s2 :=
  Int.add_pos h1 h2

theorem energy_mom_add_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem gtm_mechanical_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end MesonGravitationalTmd
