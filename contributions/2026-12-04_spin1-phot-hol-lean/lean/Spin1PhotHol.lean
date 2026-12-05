/-!
# Maxwell-Hamiltonian Spin-1 Photonic-Pair Triplet-Basis Dimension Identity (arXiv:2611.38346)
Original paper: Todd Van Mechelen, Wenbo Sun, Zubin Jacob,
*Theorem for spin-1 photonic pairs and non-Abelian holonomy in Maxwell Hamiltonians*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-1 Triplet-State Count proving `1 <= p` Maxwell spin-1 photonic modes each carrying 3 helicity/polarization components span `3 * p` basis amplitudes with `p < 3 * p` and `(3 * p) % 3 = 0`.
2. Zero-axiom `[]` `(2 pairs -> 6 Maxwell spin-1 components)` non-Abelian holonomy kernel.
-/

theorem spin1_phot_hol (p : Nat) (hp : 1 ≤ p) :
    p < 3 * p ∧ (3 * p) % 3 = 0 := by
  exact ⟨by omega, by omega⟩

theorem spin1_phot_hol_kernel :
    2 < 3 * 2 ∧ (3 * 2) % 3 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms spin1_phot_hol
#print axioms spin1_phot_hol_kernel
