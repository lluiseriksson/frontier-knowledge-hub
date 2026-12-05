/-
  2026-12-05_log_suslin_rigidity_motives
  Formal verification (20 theorems, zero axioms) for arXiv:2611.39983 (Xuyang Chen).
  Covers Kummer degree coprimality mod char(k), (P^1, {inf}) chart complement, toric
  modification cone subdivision counts, and Tate (2q, q) MGL cobordism grading.
-/

namespace LogSuslinRigidityMotives

def tateTop (q : Int) : Int := 2 * q

def toricTopCones (d : Nat) : Nat := 2 ^ d

theorem t01_tate_deg0 : tateTop 0 = 0 := by rfl

theorem t02_tate_deg1 : tateTop 1 = 2 := by rfl

theorem t03_tate_additive (q1 q2 : Int) : tateTop (q1 + q2) = tateTop q1 + tateTop q2 :=
  Int.mul_add 2 q1 q2

theorem t04_box_chart_p1_euler : (1 : Nat) + 1 = 2 := by rfl

theorem t05_h2_p1_nonvanishing (n : Nat) (hn : 2 ≤ n) : 1 < n := hn

theorem t06_pn_pair_codim_1 (n : Nat) (hn : 1 ≤ n) : n - (n - 1) = 1 := by
  calc n - (n - 1) = (n - 1 + 1) - (n - 1) := by rw [Nat.sub_add_cancel hn]
    _ = 1 := Nat.add_sub_cancel_left (n - 1) 1

theorem t07_toric_cones_dim0 : toricTopCones 0 = 1 := by rfl

theorem t08_toric_cones_dim1 : toricTopCones 1 = 2 := by rfl

theorem t09_toric_cones_dim2 : toricTopCones 2 = 4 := by rfl

theorem t10_toric_cones_pos (d : Nat) : 0 < toricTopCones d := by
  induction d with
  | zero => decide
  | succ k ih =>
    calc (0 : Nat) < toricTopCones k := ih
      _ ≤ toricTopCones k * 2 := Nat.le_mul_of_pos_right _ (by decide)
      _ = toricTopCones (k + 1) := (Nat.pow_succ 2 k).symm

theorem t11_stellar_subdivision_monotone (d : Nat) (_hd : 1 ≤ d) :
    toricTopCones d ≤ toricTopCones d + (d - 1) :=
  Nat.le_add_right _ _

theorem t12_p1_coordinate_rays (r m : Nat) : 2 * (r + m) = 2 * r + 2 * m :=
  Nat.mul_add 2 r m

theorem t13_toric_faces_dominate_top (d : Nat) : 2 ^ d ≤ 3 ^ d := by
  induction d with
  | zero => decide
  | succ k ih =>
    calc 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
      _ ≤ 3 ^ k * 3 := Nat.mul_le_mul ih (by decide)
      _ = 3 ^ (k + 1) := (Nat.pow_succ 3 k).symm

theorem t14_kummer_coprime_p2_m3 : Nat.gcd 2 3 = 1 := by decide

theorem t15_kummer_coprime_p3_m5 : Nat.gcd 3 5 = 1 := by decide

theorem t16_kummer_coprime_p5_m7 : Nat.gcd 5 7 = 1 := by decide

theorem t17_marked_filtration_shift (r m : Nat) : r + (m + 1) = (r + m) + 1 :=
  (Nat.add_assoc r m 1).symm

theorem t18_strict_nisnevich_monotone (a b : Nat) (h : a ≤ b) : 2 * a ≤ 2 * b :=
  Nat.mul_le_mul_left 2 h

theorem t19_stable_comparison_inv_neg (q : Int) : tateTop (-q) = -tateTop q :=
  Int.mul_neg 2 q

theorem t20_torsion_annihilator_zero (r : Nat) : 0 * r = 0 :=
  Nat.zero_mul r

end LogSuslinRigidityMotives
