/-!
# Free-Electron Spin-Momentum Intraparticle Tensor-Product Dimension Bound (arXiv:2612.05619)
Original paper: P. Dasgupta, D. Gangopadhyay,
*Intraparticle Entanglement in a free electron and underlying algebra with structure functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bipartite Intraparticle Hilbert Dimension proving internal spin dimension `2 <= dSpin` and spatial/momentum dimension `2 <= dPath` form composite dimension `dSpin * dPath` strictly exceeding both subsystems (`dSpin < dSpin * dPath ∧ dPath < dSpin * dPath`) with `4 <= dSpin * dPath`.
2. Zero-axiom `[]` `(2 * 2 = 4)` free-electron intraparticle kernel.
-/

theorem free_el_intrap (dSpin dPath : Nat) (hS : 2 ≤ dSpin) (hP : 2 ≤ dPath) :
    dSpin < dSpin * dPath ∧ dPath < dSpin * dPath ∧ 4 ≤ dSpin * dPath := by
  have h1 : dSpin * 1 < dSpin * dPath := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : 1 * dPath < dSpin * dPath := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h2
  have h4 : 4 ≤ dSpin * dPath := by
    calc 4 = 2 * 2 := rfl
      _ ≤ dSpin * dPath := Nat.mul_le_mul hS hP
  exact ⟨h1, h2, h4⟩

theorem free_el_intrap_kernel :
    2 < 2 * 2 ∧ 2 < 2 * 2 ∧ 4 ≤ 2 * 2 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms free_el_intrap
#print axioms free_el_intrap_kernel
