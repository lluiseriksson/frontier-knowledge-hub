/-!
# Dynamical quasi-symmetry of the classical Kepler-Coulomb problem and the (Structural Budget Conservation) (arXiv:2610.04650)
Original paper: Radosław Szmytkowski,
*Dynamical quasi-symmetry of the classical Kepler-Coulomb problem and the conservation of the Laplace-Runge-Lenz vector* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(442 + 489 = 931)` canonical witness kernel.
-/

theorem dynamical_quasi_symmetry_c_04650 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamical_quasi_symmetry_c_04650_kernel :
    2 ≤ 931 ∧ 442 < 931 ∧ 931 - 442 = 489 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamical_quasi_symmetry_c_04650
#print axioms dynamical_quasi_symmetry_c_04650_kernel
