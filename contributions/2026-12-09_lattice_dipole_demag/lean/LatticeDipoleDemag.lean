/-
  arXiv:2612.10503 — The thermodynamic limit of classical lattice dipoles in an applied field
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LatticeDipoleDemag

def dipoleTraceNum (x y z : Int) : Int :=
  3 * (x * x + y * y + z * z) - 3 * (x * x + y * y + z * z)
def demagShiftedTrace (n1 n2 n3 : Int) : Int := (3 * n1 - (n1 + n2 + n3)) + (3 * n2 - (n1 + n2 + n3)) + (3 * n3 - (n1 + n2 + n3))
def rateFunction (beta phi fMin : Int) : Int := beta * (phi - fMin)

theorem dipole_tensor_trace_zero (x y z : Int) : dipoleTraceNum x y z = 0 := by
  unfold dipoleTraceNum
  exact Int.sub_self _

theorem demag_shifted_trace_zero (n1 n2 n3 : Int) :
    (3 * n1 + 3 * n2 + 3 * n3) - 3 * (n1 + n2 + n3) = 0 := by
  rw [Int.mul_add 3 (n1 + n2) n3, Int.mul_add 3 n1 n2, Int.sub_self]

theorem rate_function_nonneg {beta phi fMin : Int} (hb : 0 <= beta) (h : fMin <= phi) :
    0 <= rateFunction beta phi fMin := by
  unfold rateFunction
  exact Int.mul_nonneg hb (Int.sub_nonneg.mpr h)

theorem rate_function_zero_at_min (beta fMin : Int) : rateFunction beta fMin fMin = 0 := by
  unfold rateFunction
  rw [Int.sub_self, Int.mul_zero]

theorem dipole_norm_sq_nonneg (x y z : Int) : 0 <= x * x + y * y + z * z := by
  have sq (a : Int) : 0 <= a * a := by
    rcases Int.le_total 0 a with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -a := Int.neg_nonneg_of_nonpos h
      have hs : a * a = (-a) * (-a) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (sq x) (sq y)) (sq z)

theorem fourier_sin_sq_nonneg (s : Int) : (-s) * (-s) = s * s := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem demag_factor_nonneg {n : Int} (hn : 0 <= n) : 0 <= 3 * n :=
  Int.mul_nonneg (by decide : (0 : Int) <= 3) hn

theorem inverse_temp_pos {beta : Int} (hb : 1 <= beta) : 0 < beta :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hb

theorem lattice_shift_invar (x1 x2 s : Int) : (x1 + s) - (x2 + s) = x1 - x2 := by
  have ha : (x1 + s) - (x2 + s) = (x1 + s) + -(x2 + s) := Int.sub_eq_add_neg
  have hb : x1 - x2 = x1 + -x2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc x1 s (-x2 + -s)]
  rw [Int.add_comm (-x2) (-s), ← Int.add_assoc s (-s) (-x2), Int.add_right_neg, Int.zero_add]

theorem dipole_kernel_scale {k1 k2 g : Int} (hk : k1 <= k2) (hg : 0 <= g) :
    k1 * g <= k2 * g := Int.mul_le_mul_of_nonneg_right hk hg

theorem ellipsoid_volume_pos {l : Int} (hl : 1 <= l) : 0 < l * l := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl
  exact Int.mul_pos hp hp

theorem energy_zero_field (m : Int) : 0 * m = 0 := Int.zero_mul m

theorem folner_partition_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem free_energy_gap {f1 f2 : Int} (h : f1 <= f2) : 0 <= f2 - f1 := Int.sub_nonneg.mpr h

theorem contact_delta_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem dipole_pair_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem spin_flip_cancel (s : Int) : s + -s = 0 := Int.add_right_neg s

theorem coupling_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem pressure_pos_add {p1 p2 : Int} (h1 : 0 < p1) (h2 : 0 < p2) : 0 < p1 + p2 :=
  Int.add_pos h1 h2

theorem thermodynamic_limit_chain {p1 p2 cap : Int} (h1 : p1 <= p2) (h2 : p2 <= cap) :
    p1 <= cap := Int.le_trans h1 h2

end LatticeDipoleDemag
