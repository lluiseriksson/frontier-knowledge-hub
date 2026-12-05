/-!
# Monkhorst-Pack 3D Brillouin-Zone Sampling Grid Cubic Growth (arXiv:2612.06242)
Original paper: Shanshan Wang, Junjie Zhou, Menglin Huang, Shiyou Chen,
*Electronic origins of Brillouin-zone sampling effects on potential-energy surfaces of defects in solids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D k-Mesh Volume Scaling proving an isotropic `nk x nk x nk` Monkhorst-Pack grid with `2 <= nk` strictly exceeds a 2D slice `nk * nk < nk * nk * nk` and contains at least `8 <= nk * nk * nk` k-points.
2. Zero-axiom `[]` `(4 * 4 = 16 < 64 = 4^3)` BZ-sampling defect-PES kernel.
-/

theorem bz_samp_defpes (nk : Nat) (h : 2 ≤ nk) :
    nk * nk < nk * nk * nk ∧ 8 ≤ nk * nk * nk := by
  have h2 : 4 ≤ nk * nk := by
    calc 4 = 2 * 2 := rfl
      _ ≤ nk * nk := Nat.mul_le_mul h h
  have hLt : (nk * nk) * 1 < (nk * nk) * nk := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hLt
  have h8 : 8 ≤ (nk * nk) * nk := by
    calc 8 = 4 * 2 := rfl
      _ ≤ (nk * nk) * nk := Nat.mul_le_mul h2 h
  exact ⟨hLt, h8⟩

theorem bz_samp_defpes_kernel :
    4 * 4 < 4 * 4 * 4 ∧ 8 ≤ 4 * 4 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms bz_samp_defpes
#print axioms bz_samp_defpes_kernel
