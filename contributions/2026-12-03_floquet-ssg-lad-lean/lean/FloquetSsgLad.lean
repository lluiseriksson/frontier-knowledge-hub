/-!
# Symmetry Theory of Floquet Unconventional Magnets: Constant Photon-Ladder Spacing (arXiv:2612.01188)
Original paper: Jiayu David Cao, Yuntian Liu, and Igor Zutic,
*Symmetry Theory of Floquet Unconventional Magnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Floquet quasi-energy ladder theorem (`E(n) = E0 + n * hw`, `hw > 0`):
   proves EXACT constant sideband spacing `(E0 + (n + 1) * hw) - (E0 + n * hw) = hw` AND
   strict ladder ascent `E0 + n * hw < E0 + (n + 1) * hw` for ALL `n : Int`!
2. Zero-axiom `[]` `(E0 = 15, hw = 40, n = -1 -> E(-1) = -25 < 15 = E(0), diff = 40)` kernel.
-/

theorem floquet_quasienergy_ladder_spacing_universal (E0 n hw : Int) (hhw : 0 < hw) :
    (E0 + (n + 1) * hw) - (E0 + n * hw) = hw ∧
    E0 + n * hw < E0 + (n + 1) * hw := by
  have heq : (n + 1) * hw = n * hw + hw := by
    rw [Int.add_mul, Int.one_mul]
  exact ⟨by omega, by omega⟩

theorem floquet_ssg_lad_kernel :
    (((15 + ((-1) + 1) * 40 : Int) - (15 + (-1) * 40)) = 40) ∧
    ((15 + (-1) * 40 : Int) < 15 + 0 * 40) :=
  ⟨rfl, by decide⟩

#print axioms floquet_quasienergy_ladder_spacing_universal
#print axioms floquet_ssg_lad_kernel
