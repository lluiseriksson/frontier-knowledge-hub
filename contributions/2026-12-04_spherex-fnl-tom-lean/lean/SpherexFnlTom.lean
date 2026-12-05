/-!
# SPHEREx Multi-Redshift Tomographic Auto-Plus-Cross Spectrum Multiplicity (arXiv:2612.04753)
Original paper: Nathan Olson, Noah Weaverdyck,
*Forecasting Robust Primordial Non-Gaussianity Constraints from SPHEREx Tomography in the Presence of Angular Systematics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tomographic Cross-Correlation Growth proving for `2 <= nZ` redshift bins, doubled unique auto-and-cross power spectra `nZ * (nZ + 1)` strictly exceed `2 * nZ` (`2 * nZ < nZ * (nZ + 1)`) with `6 <= nZ * (nZ + 1)`.
2. Zero-axiom `[]` `(5 bins -> 15 auto+cross spectra)` SPHEREx fNL tomography kernel.
-/

theorem spherex_fnl_tom (nZ : Nat) (h : 2 ≤ nZ) :
    2 * nZ < nZ * (nZ + 1) ∧ 6 ≤ nZ * (nZ + 1) := by
  have hGt : nZ * 2 < nZ * (nZ + 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_comm nZ 2] at hGt
  have h6 : 6 ≤ nZ * (nZ + 1) := by
    calc 6 = 2 * 3 := rfl
      _ ≤ nZ * (nZ + 1) := Nat.mul_le_mul h (by omega)
  exact ⟨hGt, h6⟩

theorem spherex_fnl_tom_kernel :
    2 * 5 < 5 * (5 + 1) ∧ 6 ≤ 5 * (5 + 1) := by
  exact ⟨by decide, by decide⟩

#print axioms spherex_fnl_tom
#print axioms spherex_fnl_tom_kernel
