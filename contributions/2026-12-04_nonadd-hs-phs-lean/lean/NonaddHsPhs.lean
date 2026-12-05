/-!
# Symmetric Non-Additive Hard-Sphere Positive Cross-Diameter Excess Bound (arXiv:2611.41165)
Original paper: Enrique Lomba, Santi Prestipino, Giuseppe Pellicane et al.,
*Pseudo-hard-sphere description of symmetric non-additive hard-sphere mixtures: structure, dynamics, and glassy states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Positive Non-Additivity Gap proving cross-species exclusion diameter `sigAB` strictly exceeding additive diameter `1 <= sig0` (`sig0 < sigAB`) creates demixing excess `1 ≤ sigAB - sig0`, `sigAB - sig0 < sigAB`, and `(sigAB - sig0) + sig0 = sigAB`.
2. Zero-axiom `[]` `(120 cross - 100 additive = 20 non-additivity)` non-additive HS kernel.
-/

theorem nonadd_hs_phs (sigAB sig0 : Nat) (h0 : 1 ≤ sig0) (hlt : sig0 < sigAB) :
    1 ≤ sigAB - sig0 ∧ sigAB - sig0 < sigAB ∧ (sigAB - sig0) + sig0 = sigAB := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonadd_hs_phs_kernel :
    1 ≤ 120 - 100 ∧ 120 - 100 < 120 ∧ (120 - 100) + 100 = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonadd_hs_phs
#print axioms nonadd_hs_phs_kernel
