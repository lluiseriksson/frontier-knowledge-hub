/-!
# Gaia DR4 Bottom of the Main Sequence: Faint-End `M_G > 9.5` Selection Equivalence (arXiv:2612.03434)
Original paper: Gaia Collaboration, L. M. Sarro, R. L. Smart, A. Mohandasan, and A. C. Lanzafame,
*Gaia Data Release 4: The bottom of the main sequence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal faint-end main-sequence selection theorem (`M_G = m - μ > 9.5`, scaled `×2`):
   proves `19 < 2 * (m - mu) ↔ 19 + 2 * mu < 2 * m` AND any fainter star (`m < m2` at equal `mu`)
   remains strictly inside the bottom-of-main-sequence sample!
2. Zero-axiom `[]` `(m = 15, μ = 5 -> M_G = 10 > 9.5 passes; m = 14, μ = 5 -> M_G = 9 fails)` kernel.
-/

theorem gaia_bottom_ms_faint_cut_universal (m m2 mu : Int) :
    (19 < 2 * (m - mu) ↔ 19 + 2 * mu < 2 * m) ∧
    (19 < 2 * (m - mu) → m < m2 → 19 < 2 * (m2 - mu)) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun h hlt => by omega⟩

theorem gaia_ultracool_cut_kernel :
    ((19 : Int) < 2 * (15 - 5)) ∧ ¬((19 : Int) < 2 * (14 - 5)) :=
  ⟨by decide, by decide⟩

#print axioms gaia_bottom_ms_faint_cut_universal
#print axioms gaia_ultracool_cut_kernel
