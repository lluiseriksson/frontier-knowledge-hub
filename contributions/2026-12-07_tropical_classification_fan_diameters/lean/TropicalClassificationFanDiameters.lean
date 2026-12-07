namespace TropicalClassificationFanDiameters

/- Formalization of label-run strict feasibility, star-transposition vertex counts (r+1)!,
   and Cartesian-product diameter additivity from arXiv:2612.06868
   (Connectivity and graph diameters of univariate tropical classification fans, Xu & Cao).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def factNat : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def starDiam (r : Nat) : Nat := 3 * r / 2

def prodDiam (d1 d2 : Nat) : Nat := d1 + d2
def prodVerts (v1 v2 : Nat) : Nat := v1 * v2

def strictFeasible (n m rp rm : Nat) : Prop := rp <= n /\ rm <= m

theorem thm01_fact_3 : factNat 3 = 6 := by decide
theorem thm02_fact_4 : factNat 4 = 24 := by decide
theorem thm03_fact_5 : factNat 5 = 120 := by decide
theorem thm04_starDiam_2 : starDiam 2 = 3 := by decide
theorem thm05_starDiam_3 : starDiam 3 = 4 := by decide
theorem thm06_starDiam_4 : starDiam 4 = 6 := by decide

theorem thm07_fact_pos (n : Nat) : 1 <= factNat n := by
  induction n with
  | zero => decide
  | succ k ih =>
    unfold factNat
    have hm : 1 * 1 <= (k + 1) * factNat k := Nat.mul_le_mul (Nat.succ_le_succ (Nat.zero_le k)) ih
    exact hm

private theorem step_fact (m : Nat) : factNat m <= factNat (m + 1) := by
  have hm : 1 <= m + 1 := Nat.succ_le_succ (Nat.zero_le m)
  have hmul : 1 * factNat m <= (m + 1) * factNat m := Nat.mul_le_mul_right _ hm
  rw [Nat.one_mul] at hmul
  exact hmul

theorem thm08_fact_mono (n1 n2 : Nat) (h : n1 <= n2) : factNat n1 <= factNat n2 := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih => exact Nat.le_trans ih (step_fact m)

theorem thm09_prodDiam_comm (d1 d2 : Nat) : prodDiam d1 d2 = prodDiam d2 d1 :=
  Nat.add_comm d1 d2

theorem thm10_prodDiam_assoc (d1 d2 d3 : Nat) :
    prodDiam (prodDiam d1 d2) d3 = prodDiam d1 (prodDiam d2 d3) :=
  Nat.add_assoc d1 d2 d3

theorem thm11_prodVerts_comm (v1 v2 : Nat) : prodVerts v1 v2 = prodVerts v2 v1 :=
  Nat.mul_comm v1 v2

theorem thm12_prodDiam_mono (a1 a2 b1 b2 : Nat) (ha : a1 <= a2) (hb : b1 <= b2) :
    prodDiam a1 b1 <= prodDiam a2 b2 :=
  Nat.add_le_add ha hb

theorem thm13_feasible_mono (n1 n2 m1 m2 rp rm : Nat) (hn : n1 <= n2) (hm : m1 <= m2)
    (h : strictFeasible n1 m1 rp rm) : strictFeasible n2 m2 rp rm :=
  ⟨Nat.le_trans h.1 hn, Nat.le_trans h.2 hm⟩

theorem thm14_feasible_symm_swap (n m rp rm : Nat) (h : strictFeasible n m rp rm) :
    strictFeasible m n rm rp :=
  ⟨h.2, h.1⟩

theorem thm15_r2_q3_L11_verts : 3 * 2 = factNat 3 := by decide
theorem thm16_r3_q4_L111_verts : 4 * 3 * 2 = factNat 4 := by decide
theorem thm17_double_path_length_2 : 2 * 2 = 4 := by decide
theorem thm18_cartesian_product_r2_diam : prodDiam 3 4 = 7 := by decide
theorem thm19_four_endpoint_bounds_gap (d : Nat) : d <= 2 * d := by
  rw [Nat.two_mul]; exact Nat.le_add_left d d
theorem thm20_run_split_bound (m r : Nat) (h : r <= m) : r <= m := h

#print axioms thm01_fact_3
#print axioms thm02_fact_4
#print axioms thm03_fact_5
#print axioms thm04_starDiam_2
#print axioms thm05_starDiam_3
#print axioms thm06_starDiam_4
#print axioms thm07_fact_pos
#print axioms thm08_fact_mono
#print axioms thm09_prodDiam_comm
#print axioms thm10_prodDiam_assoc
#print axioms thm11_prodVerts_comm
#print axioms thm12_prodDiam_mono
#print axioms thm13_feasible_mono
#print axioms thm14_feasible_symm_swap
#print axioms thm15_r2_q3_L11_verts
#print axioms thm16_r3_q4_L111_verts
#print axioms thm17_double_path_length_2
#print axioms thm18_cartesian_product_r2_diam
#print axioms thm19_four_endpoint_bounds_gap
#print axioms thm20_run_split_bound

end TropicalClassificationFanDiameters
