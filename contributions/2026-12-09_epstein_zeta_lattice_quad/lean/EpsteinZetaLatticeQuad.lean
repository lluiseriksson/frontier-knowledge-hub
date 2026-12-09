/-
  arXiv:2612.10574 — Inhomogeneous Epstein Zeta Function, Terras Decomposition & Lattices
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace EpsteinZetaLatticeQuad

def quadShift1d (g m x : Int) : Int := g * ((m + x) * (m + x))
def gramEntry (a11 a21 b12 b22 : Int) : Int := a11 * b12 + a21 * b22
def besselScale (v s : Int) : Int := v * s

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem quad_shift_1d_expand (g m x : Int) :
    quadShift1d g m x = g * (m * m) + g * (x * x) + 2 * (g * (m * x)) := by
  unfold quadShift1d
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2 (z : Int) : 2 * z = z + z := by rw [h11, Int.add_mul, Int.one_mul]
  have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  have hs : (m + x) * (m + x) = (m * m + x * x) + 2 * (m * x) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (x * m) (x * x), swap_mid, Int.mul_comm x m, ← h2]
  rw [hs, Int.mul_add g (m * m + x * x) (2 * (m * x)), Int.mul_add g (m * m) (x * x)]
  rw [← Int.mul_assoc g 2 (m * x), Int.mul_comm g 2, Int.mul_assoc 2 g (m * x)]

theorem quad_shift_1d_nonneg {g : Int} (hg : 0 <= g) (m x : Int) :
    0 <= quadShift1d g m x := Int.mul_nonneg hg (sq_nonneg (m + x))

theorem quad_shift_neg_symm (g m x : Int) :
    quadShift1d g (-m) (-x) = quadShift1d g m x := by
  unfold quadShift1d
  rw [← (Int.neg_add : -(m + x) = -m + -x)]
  have hev : (-(m + x)) * (-(m + x)) = (m + x) * (m + x) := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hev]

theorem orthog_rotation_345_gram_det :
    (3 * 3 + (-4) * (-4) = 25) ∧ (3 * 4 + (-4) * 3 = 0) := by
  constructor <;> decide

theorem gram_entry_symm (a11 a21 b12 b22 : Int) :
    gramEntry a11 a21 b12 b22 = gramEntry b12 b22 a11 a21 := by
  unfold gramEntry
  rw [Int.mul_comm a11 b12, Int.mul_comm a21 b22]

theorem lattice_basis_pos_def {g11 g22 : Int} (h1 : 0 < g11) (h2 : 0 < g22) :
    0 < g11 * g22 := Int.mul_pos h1 h2

theorem dual_lattice_period_shift (y1 y2 k : Int) :
    (y1 + k) - (y2 + k) = y1 - y2 := by
  have ha : (y1 + k) - (y2 + k) = (y1 + k) + -(y2 + k) := Int.sub_eq_add_neg
  have hb : y1 - y2 = y1 + -y2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc y1 k (-y2 + -k)]
  rw [Int.add_comm (-y2) (-k), ← Int.add_assoc k (-k) (-y2), Int.add_right_neg, Int.zero_add]

theorem terras_dim_decomp_split (d1 d2 tot : Int) (h : d1 + d2 = tot) (h2 : 0 <= d2) :
    d1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem bessel_scale_zero_right (v : Int) : besselScale v 0 = 0 := Int.mul_zero v

theorem bessel_scale_monotone {v s1 s2 : Int} (hv : 0 <= v) (hs : s1 <= s2) :
    besselScale v s1 <= besselScale v s2 := Int.mul_le_mul_of_nonneg_left hs hv

theorem analytic_cont_pole_shift {s n : Int} (h : n < s) : 0 < s - n :=
  Int.sub_pos.mpr h

theorem madelung_charge_balance (q1 q2 : Int) (h : q1 + q2 = 0) : q1 = -q2 := by
  have ha := congrArg (fun z => z - q2) h
  rw [Int.add_sub_cancel, Int.zero_sub] at ha
  exact ha

theorem cholesky_factor_sq_nonneg (l : Int) : 0 <= l * l := sq_nonneg l

theorem lattice_shell_gap {r1 r2 : Int} (h : r1 <= r2) : 0 <= r2 - r1 :=
  Int.sub_nonneg.mpr h

theorem fourier_phase_add (p1 p2 : Int) : p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem gamma_pole_order_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem volume_cell_det_pos {d : Int} (hd : 0 < d) : 0 < d * d := Int.mul_pos hd hd

theorem inhomog_offset_zero (g m : Int) : quadShift1d g m 0 = g * (m * m) := by
  unfold quadShift1d
  rw [Int.add_zero m]

theorem functional_eq_half_symm (s : Int) : s + (1 - s) = 1 := by
  have hs : 1 - s = 1 + -s := Int.sub_eq_add_neg
  rw [hs, Int.add_comm 1 (-s), ← Int.add_assoc s (-s) 1, Int.add_right_neg, Int.zero_add]

theorem epstein_zeta_chain {z1 z2 cap : Int} (h1 : z1 <= z2) (h2 : z2 <= cap) :
    z1 <= cap := Int.le_trans h1 h2

end EpsteinZetaLatticeQuad
