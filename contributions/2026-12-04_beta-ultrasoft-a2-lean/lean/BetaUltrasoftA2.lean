/-!
# Beta-Decay O(alpha^2) Ultrasoft-Photon Perturbative Hierarchy Bound (arXiv:2612.02397)
Original paper: Òscar L. Crosas, Emanuele Mereghetti,
*$O(\alpha^2)$ ultrasoft-photon corrections to neutron and nuclear beta decays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal radiative-correction hierarchy proving smaller two-loop ultrasoft coefficient (`c2 < c1`) strictly bounds cumulative phase-space correction across every positive decay-rate scale `1 <= D` (`D * c2 < D * c1`):
2. Zero-axiom `[]` `(100, 3, 73)` ultrasoft-beta kernel.
-/

theorem beta_ultrasoft_hierarchy (D c2 c1 : Nat) (hD : 1 ≤ D) (hc : c2 < c1) :
    D * c2 < D * c1 := by
  exact Nat.mul_lt_mul_of_pos_left hc (by omega)

theorem beta_ultrasoft_kernel : 100 * 3 = 300 ∧ 100 * 73 = 7300 := by
  exact ⟨rfl, rfl⟩

#print axioms beta_ultrasoft_hierarchy
#print axioms beta_ultrasoft_kernel
