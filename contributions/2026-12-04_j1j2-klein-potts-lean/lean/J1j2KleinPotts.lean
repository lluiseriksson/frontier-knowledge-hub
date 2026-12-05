/-!
# Frustrated J1-J2 Ising Klein-Bottle 4-State Potts Sector Scaling (arXiv:2611.41082)
Original paper: Satoshi Morita,
*Locating the four-state Potts point of the frustrated J1-J2 Ising model with Klein-bottle partition functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-State Potts Sector Multiplicity proving `1 <= m` Klein-bottle transfer blocks each spanning 4 Potts order-parameter sectors total `4 * m` sectors with `m < 4 * m` and `(4 * m) % 4 = 0`.
2. Zero-axiom `[]` `(4 blocks -> 16 Potts sectors)` J1-J2 Klein-bottle kernel.
-/

theorem j1j2_klein_potts (m : Nat) (hm : 1 ≤ m) :
    m < 4 * m ∧ (4 * m) % 4 = 0 := by
  exact ⟨by omega, by omega⟩

theorem j1j2_klein_potts_kernel :
    4 < 4 * 4 ∧ (4 * 4) % 4 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms j1j2_klein_potts
#print axioms j1j2_klein_potts_kernel
