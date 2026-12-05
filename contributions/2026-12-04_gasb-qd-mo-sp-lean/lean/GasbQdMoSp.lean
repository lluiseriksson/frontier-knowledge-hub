/-!
# (In)GaSb/AlGaSb Quantum-Dot Zeeman Doublet Symmetric-Splitting Identity (arXiv:2611.37677)
Original paper: Giulio Barbieri, José Manuel Llorens, Abhiroop Chellu et al.,
*Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Zeeman Doublet Separation proving symmetric magnetic shift `1 <= z` (`z < e0`) around zero-field transition `e0` yields lower/upper branches `(e0 - z) < (e0 + z)` separated by `(e0 + z) - (e0 - z) = 2 * z`.
2. Zero-axiom `[]` `(1000 plus/minus 12 -> splitting 24)` GaSb QD Zeeman kernel.
-/

theorem gasb_qd_mo_sp (e0 z : Nat) (hz : 1 ≤ z) (hlt : z < e0) :
    e0 - z < e0 + z ∧ (e0 + z) - (e0 - z) = 2 * z := by
  exact ⟨by omega, by omega⟩

theorem gasb_qd_mo_sp_kernel :
    1000 - 12 < 1000 + 12 ∧ (1000 + 12) - (1000 - 12) = 2 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms gasb_qd_mo_sp
#print axioms gasb_qd_mo_sp_kernel
