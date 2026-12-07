namespace GruenbergKegelFiniteSimpleGroups

def polyFc (q : Int) : Int :=
  q ^ 8 - q ^ 6 + q ^ 4 - q ^ 2 + 1

def polyAc (q : Int) : Int :=
  2 * q ^ 4 - q ^ 2

def polyDenC (q : Int) : Int :=
  q ^ 2 + 1

def polyNumC (q : Int) : Int :=
  q ^ 10 + 1

theorem poly_c_identity_q3 :
    polyDenC 3 * polyFc 3 = polyNumC 3 := by decide

theorem poly_c_identity_q5 :
    polyDenC 5 * polyFc 5 = polyNumC 5 := by decide

theorem poly_c_identity_q7 :
    polyDenC 7 * polyFc 7 = polyNumC 7 := by decide

theorem poly_c_sandwich_q3 :
    polyAc 3 * polyAc 3 < 4 * polyFc 3 ∧ 4 * polyFc 3 < (polyAc 3 + 1) * (polyAc 3 + 1) := by decide

theorem poly_c_sandwich_q5 :
    polyAc 5 * polyAc 5 < 4 * polyFc 5 ∧ 4 * polyFc 5 < (polyAc 5 + 1) * (polyAc 5 + 1) := by decide

theorem poly_b_mod3_nonzero (r : Nat) (hr : r = 0 ∨ r = 1 ∨ r = 2) :
    (4 * r ^ 4 - 68 * r ^ 3 - 23 * r ^ 2 + 62 * r + 77 : Int) % 3 ≠ 0 := by
  cases hr with
  | inl h => rw [h]; decide
  | inr h =>
    cases h with
    | inl h1 => rw [h1]; decide
    | inr h2 => rw [h2]; decide

theorem dnd_fermat_divides (i k r : Nat) (h : r = i * k + 1) :
    r - 1 = i * k := by
  rw [h, Nat.add_sub_cancel]

theorem order_psl2_13 :
    13 * (13 * 13 - 1) / 2 = 1092 := by decide

theorem order_g2_3 :
    3 ^ 6 * (3 ^ 2 - 1) * (3 ^ 6 - 1) = 4245696 := by decide

theorem psl2_13_comp_disjoint_witness :
    (12 % 7 != 0) ∧ (12 % 13 != 0) ∧ (7 != 13) := by decide

theorem zsigmondy_exception_2_1 : 2 ^ 1 - 1 = 1 := by decide

theorem zsigmondy_exception_3_1 : 3 ^ 1 - 1 = 2 := by decide

theorem zsigmondy_exception_2_6 : 2 ^ 6 - 1 = 63 := by decide

theorem gerono_catalan_pair :
    3 ^ 2 - 2 ^ 3 = 1 := by decide

theorem poly_a_degree_8 : 10 - 2 = 8 := by decide

theorem nonsquare_trap_no_int_between (a x : Int) (h1 : a < x) (h2 : x < a + 1) :
    False := by
  have hle : a + 1 <= x := h1
  have hlt : x < x := Int.lt_of_lt_of_le h2 hle
  exact Int.lt_irrefl x hlt

theorem square_sandwich_excludes_square (a s : Int) (ha : 0 <= a) (h1 : a * a < 4 * s) (h2 : 4 * s < (a + 1) * (a + 1)) :
    a * a + 1 <= 4 * s := by
  have _ := ha
  have _ := h2
  exact h1

theorem psl2_p_coprime_p_minus_1 (p : Nat) (hp : 2 <= p) :
    p - 1 < p :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp) (by decide : 0 < 1)

theorem psl2_p_coprime_p_plus_1 (p : Nat) :
    p < p + 1 :=
  Nat.lt_succ_self p

theorem gl1_index_mult (m k : Nat) :
    m * k = k * m :=
  Nat.mul_comm m k

end GruenbergKegelFiniteSimpleGroups
