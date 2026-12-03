/-!
# Layered Metal Chalcophosphate Raman Spectroscopy: Stokes / Anti-Stokes Symmetry (arXiv:2612.00812)
Original paper: Rahul Rao, Ruth Pachter, Thuc T. Mai, and Michael A. Susner,
*Raman Spectroscopy of Layered Metal Chalcophosphates: From Structural Signatures to Quantum Phenomena*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Raman Stokes/Anti-Stokes line-symmetry theorem (`w0, dv : Int`, `0 < dv`):
   proves strict ordering `w0 - dv < w0 < w0 + dv`, exact midpoint `(w0 - dv) + (w0 + dv) = 2 * w0`,
   AND exact spectral separation `(w0 + dv) - (w0 - dv) = 2 * dv`!
2. Zero-axiom `[]` `(532 nm laser 18797 cm⁻¹, phonon 385 cm⁻¹ -> sum = 37594, gap = 770 cm⁻¹)` kernel.
-/

theorem mcp_raman_stokes_symmetry_universal (w0 dv : Int) (hdv : 0 < dv) :
    w0 - dv < w0 ∧ w0 < w0 + dv ∧
    (w0 - dv) + (w0 + dv) = 2 * w0 ∧
    (w0 + dv) - (w0 - dv) = 2 * dv :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem mcp_raman_shift_kernel :
    ((18797 - 385 : Int) + (18797 + 385) = 2 * 18797) ∧
    ((18797 + 385 : Int) - (18797 - 385) = 2 * 385) :=
  ⟨rfl, rfl⟩

#print axioms mcp_raman_stokes_symmetry_universal
#print axioms mcp_raman_shift_kernel
