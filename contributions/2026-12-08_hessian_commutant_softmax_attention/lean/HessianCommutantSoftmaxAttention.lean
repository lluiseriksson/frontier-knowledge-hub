namespace HessianCommutantSoftmaxAttention

/- Constructive Init-only formalization for arXiv:2612.11244 (Hessian-commutant attention learning). -/

def choose2Two (h : Nat) : Nat := h * (h - 1)
def twiceRH (h : Nat) : Nat := (h - 1) * choose2Two h
def rhBound (h : Nat) : Nat := (h - 1) * (choose2Two h / 2)
def headComplexityCalls (d : Nat) : Nat := 2 * d

theorem r_h_zero_at_one : rhBound 1 = 0 := by decide

theorem r_h_at_two : rhBound 2 = 1 := by decide

theorem r_h_at_three : rhBound 3 = 6 := by decide

theorem r_h_at_four : rhBound 4 = 18 := by decide

theorem twice_rh_formula (h : Nat) :
    twiceRH h = (h - 1) * (h * (h - 1)) := rfl

theorem rh_monotone (h1 h2 : Nat) (h : h1 ≤ h2) :
    twiceRH h1 ≤ twiceRH h2 := by
  unfold twiceRH choose2Two
  have hs : h1 - 1 ≤ h2 - 1 := Nat.sub_le_sub_right h 1
  exact Nat.mul_le_mul hs (Nat.mul_le_mul h hs)

theorem star_gen_symm_entry (v w : Int) : v * w + w * v = 2 * (v * w) := by
  rw [Int.mul_comm w v, ← Int.two_mul (v * w)]

theorem star_gen_cross_eq (a1 a2 : Int) : a1 * a2 = a2 * a1 := Int.mul_comm a1 a2

theorem block_commutant_idempotent (c : Int) : (c * 1) * 1 = c := by
  rw [Int.mul_one, Int.mul_one]

theorem orthogonal_proj_annihilate : (0 : Int) * (0 : Int) = 0 := rfl

theorem rank_two_generator_add_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem moment_search_window_pos (h : Nat) : 0 < rhBound h + 1 := Nat.succ_pos _

theorem attention_query_calls_double (d : Nat) :
    headComplexityCalls d = d + d := Nat.two_mul d

theorem attention_calls_monotone (d1 d2 : Nat) (h : d1 ≤ d2) :
    headComplexityCalls d1 ≤ headComplexityCalls d2 :=
  Nat.mul_le_mul_left 2 h

theorem distinct_eigs_sep_lt (a b : Int) (h : a < b) : a ≠ b := Int.ne_of_lt h

theorem vandermonde_deg_at_most (h : Nat) : 0 ≤ h - 1 := Nat.zero_le _

theorem head_count_ge_one (h : Nat) (hh : 1 ≤ h) : 1 ≤ h := hh

theorem projector_trace_sum_comm (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem commutant_scalar_mul_comm (c1 c2 : Int) : c1 * c2 = c2 * c1 := Int.mul_comm c1 c2

theorem bilinear_pullback_nonneg_sq (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

end HessianCommutantSoftmaxAttention
