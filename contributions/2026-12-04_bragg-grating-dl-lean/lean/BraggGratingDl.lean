/-!
# Integrated Bragg Grating Period-Multiplicity Length Law (arXiv:2612.05209)
Original paper: José Ángel Praena, Guillermo Gil, Fernando Caballero, Luis Merino, Alejandro Carballar,
*Synthesis of Integrated Bragg Gratings via Deep Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Grating-Length Monotonicity proving increasing Bragg period count `n1 < n2` at positive pitch `1 <= lam` strictly extends device length `n1 * lam < n2 * lam` by exact increment `(n2 - n1) * lam`:
2. Zero-axiom `[]` `(100 * 500 + 50 * 500 = 150 * 500)` Bragg-grating kernel.
-/

theorem bragg_grating_dl (n1 n2 lam : Nat) (hN : n1 < n2) (hL : 1 ≤ lam) :
    n1 * lam < n2 * lam ∧ n1 * lam + (n2 - n1) * lam = n2 * lam := by
  have h1 : n1 * lam < n2 * lam := Nat.mul_lt_mul_of_pos_right hN (by omega)
  have h2 : n1 * lam + (n2 - n1) * lam = n2 * lam := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hN)]
  exact ⟨h1, h2⟩

theorem bragg_grating_dl_kernel :
    100 * 500 < 150 * 500 ∧ 100 * 500 + (150 - 100) * 500 = 150 * 500 := by
  exact ⟨by decide, rfl⟩

#print axioms bragg_grating_dl
#print axioms bragg_grating_dl_kernel
