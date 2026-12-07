namespace LikelihoodOfLikelyIntersections

def dimAg (g : Nat) : Nat :=
  g * (g + 1) / 2

def dimMg (g : Nat) : Nat :=
  3 * g - 3

def torelliCodim (g : Nat) : Nat :=
  (g - 2) * (g - 3) / 2

def arithBezoutErr (n dx dy : Nat) : Nat :=
  3 * (n * n) * dx * dy

theorem dim_ag_1 : dimAg 1 = 1 := by decide

theorem dim_ag_4 : dimAg 4 = 10 := by decide

theorem dim_mg_4 : dimMg 4 = 9 := by decide

theorem mumford_serre_g4_match : dimMg 4 + 1 = dimAg 4 := by decide

theorem dim_ag_5 : dimAg 5 = 15 := by decide

theorem cubic_threefold_ij_g5_match : 10 + 5 = dimAg 5 := by decide

theorem dim_ag_6 : dimAg 6 = 21 := by decide

theorem dim_mg_6 : dimMg 6 = 15 := by decide

theorem totally_real_deg6_match : dimMg 6 + 6 = dimAg 6 := by decide

theorem torelli_codim_g2_zero : torelliCodim 2 = 0 := by decide

theorem torelli_codim_g3_zero : torelliCodim 3 = 0 := by decide

theorem torelli_codim_g4_one : torelliCodim 4 = 1 := by decide

theorem elliptic_factor_surplus (g : Nat) (hg : 2 <= g) :
    2 <= 2 * g - 2 := by
  have h4 : 4 <= 2 * g := by
    have ha : 2 * 2 <= 2 * g := Nat.mul_le_mul_left 2 hg
    exact ha
  exact Nat.le_sub_of_add_le h4

theorem dim_ag_step (g : Nat) :
    g * (g + 1) + 2 * (g + 1) = (g + 1) * (g + 2) := by
  rw [Nat.mul_comm g (g + 1), Nat.mul_comm 2 (g + 1), ← Nat.mul_add (g + 1) g 2]

theorem dim_mg_monotone (g1 g2 : Nat) (h : g1 <= g2) :
    dimMg g1 <= dimMg g2 := by
  unfold dimMg
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 3 h) 3

theorem arith_bezout_err_symm (n dx dy : Nat) :
    arithBezoutErr n dx dy = arithBezoutErr n dy dx := by
  unfold arithBezoutErr
  rw [Nat.mul_assoc (3 * (n * n)) dx dy, Nat.mul_comm dx dy, ← Nat.mul_assoc (3 * (n * n)) dy dx]

theorem arith_bezout_err_monotone_n (n1 n2 dx dy : Nat) (h : n1 <= n2) :
    arithBezoutErr n1 dx dy <= arithBezoutErr n2 dx dy := by
  unfold arithBezoutErr
  exact Nat.mul_le_mul_right dy (Nat.mul_le_mul_right dx (Nat.mul_le_mul_left 3 (Nat.mul_le_mul h h)))

theorem arith_bezout_zero_deg (n dy : Nat) :
    arithBezoutErr n 0 dy = 0 := by
  unfold arithBezoutErr
  rw [Nat.mul_zero, Nat.zero_mul]

theorem hodge_generic_complement_sum (v x : Nat) (h : v <= x) :
    v + (x - v) = x :=
  Nat.add_sub_of_le h

theorem ag_step_div_identity (g : Nat) :
    (g * (g + 1) + 2 * (g + 1)) / 2 = (g + 1) * (g + 2) / 2 := by
  rw [dim_ag_step]

end LikelihoodOfLikelyIntersections
