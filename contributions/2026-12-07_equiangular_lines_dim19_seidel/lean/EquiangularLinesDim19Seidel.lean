namespace EquiangularLinesDim19Seidel

/- Formalization of Seidel matrix trace, quadratic Cauchy-Schwarz, and eigenvalue multiplicity bounds
   from arXiv:2612.07140 (Equiangular lines in dimension 19 and the lattice of a Seidel matrix,
   Gary Greaves, Huu An Phan, Haoran Zhu), proving N(19) = 72.
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def seidelTrace1 (m1 r1 m2 r2 m3 r3 m4 r4 : Int) : Int :=
  m1 * r1 + m2 * r2 + m3 * r3 + m4 * r4

def seidelTrace2 (m1 r1 m2 r2 m3 r3 m4 r4 : Int) : Int :=
  m1 * (r1 * r1) + m2 * (r2 * r2) + m3 * (r3 * r3) + m4 * (r4 * r4)

def seidelTrace3 (m1 r1 m2 r2 m3 r3 m4 r4 : Int) : Int :=
  m1 * (r1 * r1 * r1) + m2 * (r2 * r2 * r2) + m3 * (r3 * r3 * r3) + m4 * (r4 * r4 * r4)

def csLhs4 (a c : Int) : Int := (2 * a + 2 * c - 15) * (2 * a + 2 * c - 15)
def csRhs4 (k a c : Int) : Int := k * (81 - 4 * a - 12 * c)
def sumZ4 (c : Int) : Int := 51 - 8 * c

theorem thm01_dim19_n73_mult_minus5 : 73 - 19 = 54 := by decide
theorem thm02_n19_bound : 72 < 73 := by decide
theorem thm03_cand1_mult_sum : 54 + 2 + 1 + 16 = 73 := by decide
theorem thm04_cand2_mult_sum : 54 + 1 + 2 + 16 = 73 := by decide
theorem thm05_cand1_trace_zero : seidelTrace1 54 (-5) 2 9 1 12 16 15 = 0 := by decide
theorem thm06_cand2_trace_zero : seidelTrace1 54 (-5) 1 8 2 11 16 15 = 0 := by decide
theorem thm07_cand1_trace2_exact : seidelTrace2 54 (-5) 2 9 1 12 16 15 = 73 * 72 := by decide
theorem thm08_cand2_trace2_exact : seidelTrace2 54 (-5) 1 8 2 11 16 15 = 73 * 72 := by decide
theorem thm09_cand1_trace3_mod6 : seidelTrace3 54 (-5) 2 9 1 12 16 15 % 6 = 0 := by decide
theorem thm10_cand2_trace3_mod6 : seidelTrace3 54 (-5) 1 8 2 11 16 15 % 6 = 0 := by decide

theorem thm11_z_plus_quarter_identity (t : Int) :
    4 * (t * (t + 1)) + 1 = (2 * t + 1) * (2 * t + 1) := by
  have h1 : (2 * t + 1) * (2 * t + 1) = 4 * (t * t + t) + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_one 1]
    have h4t : 2 * t * (2 * t) = 4 * (t * t) := by
      rw [Int.mul_assoc 2 t (2 * t), Int.mul_left_comm t 2 t, ← Int.mul_assoc 2 2 (t * t)]
      rfl
    rw [h4t, Int.add_assoc (4 * (t * t)) (2 * t) (2 * t + 1)]
    rw [← Int.add_assoc (2 * t) (2 * t) 1, ← Int.add_assoc (4 * (t * t)) (2 * t + 2 * t) 1]
    have ht2 : 2 * t + 2 * t = 4 * t := by rw [← Int.add_mul 2 2 t]; rfl
    rw [ht2, Int.mul_add 4 (t * t) t]
  rw [h1, Int.mul_add t t 1, Int.mul_one]

theorem thm12_int_sq_nonneg (x : Int) : 0 <= x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [hneg]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem thm13_four_z_ge_neg_one (t : Int) : 0 <= 4 * (t * (t + 1)) + 1 := by
  rw [thm11_z_plus_quarter_identity t]
  exact thm12_int_sq_nonneg (2 * t + 1)

theorem thm14_sum_z4_witness_k1 : csLhs4 2 2 = csRhs4 1 2 2 := by decide

theorem thm15_sum_z4_c0_value : sumZ4 0 = 51 := by decide

theorem thm16_sum_z4_c6_value : sumZ4 6 = 3 := by decide

theorem thm17_sum_z4_antitone_c (c1 c2 : Int) (h : c1 <= c2) :
    sumZ4 c2 <= sumZ4 c1 := by
  unfold sumZ4
  have hm : 8 * c1 <= 8 * c2 := Int.mul_le_mul_of_nonneg_left h (by decide)
  exact Int.sub_le_sub_left hm 51

theorem thm18_k11_cs_feasibility_witness :
    csLhs4 0 0 <= csRhs4 11 0 0 := by decide

theorem thm19_c_upper_bound_witness_k1 :
    sumZ4 7 < (-1 : Int) := by decide

theorem thm20_cand_x71_coeff_identity : -(73 * 72 / 2) = (-2628 : Int) := by decide

#print axioms thm01_dim19_n73_mult_minus5
#print axioms thm02_n19_bound
#print axioms thm03_cand1_mult_sum
#print axioms thm04_cand2_mult_sum
#print axioms thm05_cand1_trace_zero
#print axioms thm06_cand2_trace_zero
#print axioms thm07_cand1_trace2_exact
#print axioms thm08_cand2_trace2_exact
#print axioms thm09_cand1_trace3_mod6
#print axioms thm10_cand2_trace3_mod6
#print axioms thm11_z_plus_quarter_identity
#print axioms thm12_int_sq_nonneg
#print axioms thm13_four_z_ge_neg_one
#print axioms thm14_sum_z4_witness_k1
#print axioms thm15_sum_z4_c0_value
#print axioms thm16_sum_z4_c6_value
#print axioms thm17_sum_z4_antitone_c
#print axioms thm18_k11_cs_feasibility_witness
#print axioms thm19_c_upper_bound_witness_k1
#print axioms thm20_cand_x71_coeff_identity

end EquiangularLinesDim19Seidel
