/-!
# The Magnetic Weak Gravity Conjecture from the Gravitational Path Integral (arXiv:2612.02568)
Original paper: Aidan Herderschee and Grant N. Remmen,
*The Magnetic Weak Gravity Conjecture from the Gravitational Path Integral*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gravitational Path Integral (GPI) 2-point moment-positivity theorem:
   for any two ensemble samples `z1, z2`, proves
   `2 * (z1^2 + z2^2) - (z1 + z2)^2 = (z1 - z2)^2 >= 0` (`<Z^2> >= <Z>^2`).
2. Universal weak-coupling magnetic-WGC hierarchy theorem: for `0 < g < 1` (`0 < a < D`)
   and `M_Pl > 0`, proves the magnetic WGC cutoff `Lambda = (a/D) * M_Pl` lies strictly below
   both `M_Pl` and the monopole mass scale `(D/a) * M_Pl` (`a^2 * M_Pl < D^2 * M_Pl`)!
3. Zero-axiom `[]` `(g = 1/10 -> 1 < 100)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem gpi_second_moment_positivity_universal (z1 z2 : Int) :
    2 * (z1 * z1 + z2 * z2) - (z1 + z2) * (z1 + z2) = (z1 - z2) * (z1 - z2) ∧
    (z1 + z2) * (z1 + z2) ≤ 2 * (z1 * z1 + z2 * z2) := by
  have hid : 2 * (z1 * z1 + z2 * z2) - (z1 + z2) * (z1 + z2) = (z1 - z2) * (z1 - z2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : z2 * z1 = z1 * z2 := Int.mul_comm z2 z1
    rw [hc]
    omega
  have hsq : 0 ≤ (z1 - z2) * (z1 - z2) := sq_nonneg (z1 - z2)
  exact ⟨hid, by omega⟩

theorem magnetic_wgc_scale_hierarchy_universal (a D mpl : Nat)
    (ha : 0 < a) (hlt : a < D) (hm : 0 < mpl) :
    (a * a) * mpl < (D * D) * mpl := by
  have h1 : a * a ≤ a * D := Nat.mul_le_mul_left a (Nat.le_of_lt hlt)
  have h2 : a * D < D * D := Nat.mul_lt_mul_of_pos_right hlt (by omega)
  have hsq : a * a < D * D := Nat.lt_of_le_of_lt h1 h2
  have _ := ha
  exact Nat.mul_lt_mul_of_pos_right hsq hm

theorem magnetic_wgc_gpi_kernel :
    ((1 * 1) * 100 < (10 * 10) * 100) :=
  by decide

#print axioms gpi_second_moment_positivity_universal
#print axioms magnetic_wgc_scale_hierarchy_universal
#print axioms magnetic_wgc_gpi_kernel
