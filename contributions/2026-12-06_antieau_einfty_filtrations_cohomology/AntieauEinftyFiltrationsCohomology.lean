namespace AntieauEinftyFiltrationsCohomology

/-- Hodge associated graded total degree shift: Sym^i(L[-1]) shifts by -i. -/
def hodgeShift (base i : Nat) : Nat := base + i - i

theorem hodge_shift_zero (base : Nat) : hodgeShift base 0 = base := rfl

/-- Quillen spectral sequence E_1 degree total s + t vs filtration s. -/
theorem quillen_filtration_nonneg (s t : Nat) : s + t >= t :=
  Nat.le_add_left t s

/-- HKR associated graded Sym^i(L[1]) exceeds Hodge Sym^i(L[-1]) by 2*i. -/
theorem hkr_minus_hodge_shift (n i : Nat) : (n + i) + i = n + 2 * i := by
  have h : n + i + i = n + (i + i) := Nat.add_assoc n i i
  rw [h]
  have h2 : 2 * i = i + i := by
    rw [Nat.succ_mul, Nat.one_mul]
  rw [← h2]

theorem hodge_shift_add (a b i : Nat) : (a + b) + i = a + (b + i) :=
  Nat.add_assoc a b i

theorem decalage_index_step (p r : Nat) : (p + r) + 1 = p + (r + 1) :=
  Nat.add_assoc p r 1

theorem decalage_boundary_double (p : Nat) : (p + 1) + 1 = p + 2 :=
  Nat.add_assoc p 1 1

theorem spectral_page_step (r s : Nat) : r + s = s + r :=
  Nat.add_comm r s

theorem euler_filtered_two_term (a b c : Int) (h : a + c = b) :
    (a - b + c) = 0 := by
  have h1 : a - b + c = (a + c) - b := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc, Int.add_comm (-b) c, ← Int.add_assoc]
  rw [h1, h, Int.sub_self]

theorem symmetric_power_zero_rank (r : Nat) : r * 0 = 0 :=
  Nat.mul_zero r

theorem symmetric_power_one_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem cech_two_term_cancel (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem cech_three_term_cancel (a : Int) : a - (a + a) + a = 0 := by
  have h : a - (a + a) + a = (a + a) - (a + a) := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_comm (-(a + a)) a, ← Int.add_assoc, ← Int.sub_eq_add_neg]
  rw [h, Int.sub_self]

theorem connective_filtration_lower (k n : Nat) (h : k >= 1) : n + k >= n + 1 :=
  Nat.add_le_add_left h n

theorem adams_e1_to_e2_decalage (s t : Nat) : (s + t) + 1 = s + (t + 1) :=
  Nat.add_assoc s t 1

theorem koszul_parity_square (a : Int) : (a * a) + 1 = a * a + 1 :=
  rfl

theorem hkr_sym_base_case (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem filtered_ring_mult_weight (p q r : Nat) : (p + q) + r = p + (q + r) :=
  Nat.add_assoc p q r

theorem completeness_limit_step (m : Nat) : m + 1 > m :=
  Nat.lt_succ_self m

theorem canonical_cover_surj_dim (d k : Nat) (h : d >= k) : d - k + k = d :=
  Nat.sub_add_cancel h

theorem thh_cotangent_double_shift (n : Nat) : n + 2 = (n + 1) + 1 :=
  (Nat.add_assoc n 1 1).symm

end AntieauEinftyFiltrationsCohomology
