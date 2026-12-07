namespace DiagonalGreenCurrentsJacquetRallis

def exteriorDim (n : Nat) : Nat :=
  2 ^ n

def cayleyDenomSq (u : Int) : Int :=
  1 + u * u

def cayleyUnitSqSum (u : Int) : Int :=
  (1 - u * u) * (1 - u * u) + (2 * u) * (2 * u)

def cliffordDegShift (p : Nat) : Nat :=
  p + 1

theorem exterior_dim_zero : exteriorDim 0 = 1 := rfl

theorem exterior_dim_n2 : exteriorDim 2 = 4 := by decide

theorem exterior_dim_n3 : exteriorDim 3 = 8 := by decide

theorem exterior_dim_succ (n : Nat) :
    exteriorDim (n + 1) = 2 * exteriorDim n := by
  unfold exteriorDim
  rw [Nat.pow_succ, Nat.mul_comm]

theorem cayley_denom_pos (u : Int) :
    1 <= cayleyDenomSq u := by
  unfold cayleyDenomSq
  have hsq : 0 <= u * u := by
    cases Int.le_total 0 u with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      rw [← Int.neg_mul_neg u u]
      have hn : 0 <= -u := Int.neg_nonneg_of_nonpos h
      exact Int.mul_nonneg hn hn
  have h1 : (1 : Int) + 0 <= 1 + u * u := Int.add_le_add_left hsq 1
  rw [Int.add_zero] at h1
  exact h1

theorem cayley_denom_nonzero (u : Int) :
    cayleyDenomSq u ≠ 0 := by
  intro h
  have h1 : (1 : Int) <= 0 := by
    have ha := cayley_denom_pos u
    rw [h] at ha
    exact ha
  exact absurd h1 (by decide)

theorem cayley_unit_t0 : cayleyUnitSqSum 0 = cayleyDenomSq 0 * cayleyDenomSq 0 := by decide

theorem cayley_unit_t1 : cayleyUnitSqSum 1 = cayleyDenomSq 1 * cayleyDenomSq 1 := by decide

theorem cayley_unit_t2 : cayleyUnitSqSum 2 = cayleyDenomSq 2 * cayleyDenomSq 2 := by decide

theorem cayley_unit_t3 : cayleyUnitSqSum 3 = cayleyDenomSq 3 * cayleyDenomSq 3 := by decide

theorem hermitian_diag_real (a b : Int) (h : b = 0) :
    a * a + b * b = a * a := by
  rw [h, Int.zero_mul, Int.add_zero]

theorem hermitian_offdiag_norm_symm (a b : Int) :
    a * a + (-b) * (-b) = a * a + b * b := by
  rw [Int.neg_mul_neg]

theorem unitary_trace_add_swap (a b : Int) :
    a + b = b + a := Int.add_comm a b

theorem cayley_hamilton_2x2_witness :
    (3 : Int) * 3 + 5 - 2 * 3 - 8 = 0 := by decide

theorem functional_calculus_degree_cap (n : Nat) :
    n <= n + 1 := Nat.le_succ n

theorem superconnection_form_degree_even (j : Nat) :
    (2 * j) % 2 = 0 := by
  rw [Nat.mul_comm, Nat.mul_mod_left]

theorem superconnection_deg_shift_up (p : Nat) :
    p < cliffordDegShift p := Nat.lt_succ_self p

theorem displacement_one_minus_norm_pos (n den : Nat) (h : n < den) :
    1 <= den - n :=
  Nat.le_sub_of_add_le (by rw [Nat.add_comm 1 n]; exact h)

theorem n2_case_dim_u3 : 2 + 1 = 3 := rfl

theorem green_current_pair_degree_sum (p q : Nat) :
    p + q = q + p := Nat.add_comm p q

end DiagonalGreenCurrentsJacquetRallis
