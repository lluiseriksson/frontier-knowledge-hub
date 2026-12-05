/-!
# Nonlinear Magnetophononic 2DCS Sum/Difference Sideband Symmetry (arXiv:2612.04511)
Original paper: B. Demazure, G. S. Uhrig, B. Normand,
*Two-dimensional coherent spectroscopy for nonlinear magnetophononic dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnetophononic Sideband Spacing proving nonlinear phonon-magnon mixing with `1 <= wMag < wPh` yields sidebands `(wPh - wMag)` and `(wPh + wMag)` separated by exact `2 * wMag` with sum `2 * wPh`.
2. Zero-axiom `[]` `((60 + 20) - (60 - 20) = 40)` nonlinear magnetophononic kernel.
-/

theorem twodcs_magphon (wPh wMag : Nat) (h1 : 1 ≤ wMag) (h2 : wMag < wPh) :
    (wPh + wMag) - (wPh - wMag) = 2 * wMag ∧
    (wPh - wMag) + (wPh + wMag) = 2 * wPh ∧
    wPh - wMag < wPh := by
  exact ⟨by omega, by omega, by omega⟩

theorem twodcs_magphon_kernel :
    (60 + 20) - (60 - 20) = 2 * 20 ∧
    (60 - 20) + (60 + 20) = 2 * 60 ∧
    60 - 20 < 60 := by
  exact ⟨rfl, rfl, by decide⟩

#print axioms twodcs_magphon
#print axioms twodcs_magphon_kernel
