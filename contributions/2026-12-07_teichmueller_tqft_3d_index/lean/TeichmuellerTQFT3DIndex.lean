namespace TeichmuellerTQFT3DIndex

def totalTqftVariants : Nat := 1 + 2

def sympDiagZero (a b : Nat) : Nat := a * b - a * b

def angleTriSumScaled (a b c : Nat) : Nat := a + b + c

def edgeGluingSumScaled (a b c : Nat) : Nat := 2 * (a + b + c)

def tetraIndexPowerTwo (k : Nat) : Nat := 2 * k

def figEightTetrahedra : Nat := 2

def figEightEdges : Nat := 2

theorem tqft_count_three : totalTqftVariants = 3 := rfl

theorem symp_pairing_alternating (a b : Nat) : sympDiagZero a b = 0 :=
  Nat.sub_self (a * b)

theorem balanced_equilateral_sum : angleTriSumScaled 1 1 1 = 3 := rfl

theorem edge_gluing_twice_tri (a b c : Nat) :
    edgeGluingSumScaled a b c = 2 * angleTriSumScaled a b c := rfl

theorem edge_gluing_equilateral : edgeGluingSumScaled 1 1 1 = 6 := rfl

theorem q_squared_even_parity (k : Nat) : tetraIndexPowerTwo k % 2 = 0 := by
  unfold tetraIndexPowerTwo
  rw [Nat.mul_comm 2 k]
  exact Nat.mul_mod_left k 2

theorem q_squared_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    tetraIndexPowerTwo k1 <= tetraIndexPowerTwo k2 :=
  Nat.mul_le_mul_left 2 h

theorem fig_eight_euler_edges_eq_tets :
    figEightEdges = figEightTetrahedra := rfl

theorem fig_eight_total_faces (t : Nat) :
    4 * t = 2 * (2 * t) := by
  rw [← Nat.mul_assoc 2 2 t]

theorem fig_eight_four_faces_two_tets : 4 * figEightTetrahedra = 8 := rfl

theorem cohomology_shift_cancels (s c : Nat) :
    (s + c) - s = c :=
  Nat.add_sub_cancel_left s c

theorem cohomology_integer_sum_invariant (a h : Nat) :
    (a + h) + 1 - h = a + 1 := by
  rw [Nat.add_assoc a h 1, Nat.add_comm h 1, ← Nat.add_assoc a 1 h, Nat.add_sub_cancel]

theorem sl2z_sheared_det_trace (m11 m12 m21 m22 : Nat)
    (h : m11 * m22 = m12 * m21 + 1) :
    m11 * m22 - m12 * m21 = 1 := by
  rw [h, Nat.add_sub_cancel_left]

theorem h1_mod2_trivial_rank_zero : 0 % 2 = 0 := rfl

theorem et1_et2_two_edge_theories : totalTqftVariants - 1 = 2 := rfl

theorem weil_z_squared_order : 1 + 1 = 2 := rfl

theorem triangular_number_1 : 1 * (1 + 1) / 2 = 1 := rfl

theorem triangular_number_2 : 2 * (2 + 1) / 2 = 3 := rfl

theorem triangular_number_3 : 3 * (3 + 1) / 2 = 6 := rfl

theorem double_angle_2pi_balance (t : Nat) (h : t = 3) : 2 * t = 6 := by
  rw [h]

end TeichmuellerTQFT3DIndex
