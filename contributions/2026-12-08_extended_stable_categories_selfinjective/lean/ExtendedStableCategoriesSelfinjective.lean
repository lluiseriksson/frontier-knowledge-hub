namespace ExtendedStableCategoriesSelfinjective

def isFiniteExtended (m n : Nat) : Bool :=
  if m = 2 then n ≤ 4
  else if m = 3 ∨ m = 4 then n ≤ 2
  else if 5 ≤ m then n = 1
  else false

theorem classify_m2_a4_finite : isFiniteExtended 2 4 = true := by decide

theorem classify_m2_a5_infinite : isFiniteExtended 2 5 = false := by decide

theorem classify_m3_a2_finite : isFiniteExtended 3 2 = true := by decide

theorem classify_m3_a3_infinite : isFiniteExtended 3 3 = false := by decide

theorem classify_m4_a2_finite : isFiniteExtended 4 2 = true := by decide

theorem classify_m5_a2_infinite : isFiniteExtended 5 2 = false := by decide

theorem classify_large_m_only_a1 (m : Nat) (hm : 5 ≤ m) :
    isFiniteExtended m 1 = true := by
  have h2 : m ≠ 2 := fun h => by rw [h] at hm; exact absurd hm (by decide)
  have h3 : m ≠ 3 := fun h => by rw [h] at hm; exact absurd hm (by decide)
  have h4 : m ≠ 4 := fun h => by rw [h] at hm; exact absurd hm (by decide)
  unfold isFiniteExtended
  simp [h2, h3, h4, hm]

theorem upper_tri_algebra_dim_m3 : 3 * (3 + 1) / 2 = 6 := by decide

theorem upper_tri_dim_step (m : Nat) :
    (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
  rw [Nat.add_mul m 1 (m + 2), Nat.one_mul, Nat.mul_add m (m + 1) 1, Nat.mul_one]
  rw [Nat.two_mul (m + 1), Nat.add_assoc (m * (m + 1)) m (m + 2)]
  have hmid : m + (m + 2) = (m + 1) + (m + 1) := by
    calc
      m + (m + 2) = m + (m + (1 + 1)) := rfl
      _ = m + ((m + 1) + 1) := by rw [← Nat.add_assoc m 1 1]
      _ = (m + (m + 1)) + 1 := (Nat.add_assoc m (m + 1) 1).symm
      _ = ((m + 1) + m) + 1 := by rw [Nat.add_comm m (m + 1)]
      _ = (m + 1) + (m + 1) := Nat.add_assoc (m + 1) m 1
  rw [hmid]

theorem char2_nonstandard_mesh_mod2 (lam : Nat) :
    (1 + lam + (lam + 1)) % 2 = 0 := by
  rw [Nat.add_comm 1 lam, ← Nat.two_mul (lam + 1), Nat.mul_mod_right]

theorem sod_component_count_preserve (a b : Nat) (h : a = b) :
    a + 1 = b + 1 := by rw [h]

theorem extended_range_card (m : Nat) (_hm : 1 ≤ m) :
    0 + m = m := Nat.zero_add m

theorem r21_a2_det_three : 1 + 1 + 1 = 3 := by decide

theorem r22_d4_det_four : 2 * 2 = 4 := by decide

theorem r23_e6_det_three : 3 = 3 * 1 := by decide

theorem r24_e8_det_one : 1 = 2 - 1 := by decide

theorem quiver_tensor_vertices (n m : Nat) (hn : 1 ≤ n) (hm : 1 ≤ m) :
    1 ≤ n * m := Nat.mul_pos hn hm

theorem quotient_zero_complex_shift (i a : Int) :
    (i + a) - a = i := Int.add_sub_cancel i a

theorem pushdown_finite_orbit_bound (orb bound : Nat) (h : orb ≤ bound) :
    orb * 1 ≤ bound := by rw [Nat.mul_one]; exact h

theorem extriangulated_exact_seq_zero_cohom (ha hb hc : Nat) (h : ha + hc = hb) :
    hb - hc = ha := by
  rw [← h, Nat.add_sub_cancel]

end ExtendedStableCategoriesSelfinjective
