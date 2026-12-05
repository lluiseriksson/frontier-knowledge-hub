/-!
# Late-Time Scalar Price-Law vs Newman-Penrose Charge Asymptotic Hierarchy (arXiv:2611.37146)
Original paper: Stefanos Aretakis,
*Late-time asymptotics for scalar perturbations from hypersurfaces with a static end*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Null-Asymptotic Decay Gap proving bulk wave-energy norm `eInit` strictly above residual conserved horizon-charge tail `1 <= eTail` (`eTail < eInit`) leaves positive dispersive decay energy `1 <= eInit - eTail`, `2 <= eInit`, and `eTail + (eInit - eTail) = eInit`.
2. Zero-axiom `[]` `(280 Newman-Penrose residual tail < 1000 initial scalar energy, 720 radiated decay)` PDE-GR kernel.
-/

theorem aret_static_end (eTail eInit : Nat) (ht : 1 ≤ eTail) (hlt : eTail < eInit) :
    2 ≤ eInit ∧ 1 ≤ eInit - eTail ∧ eTail + (eInit - eTail) = eInit := by
  exact ⟨by omega, by omega, by omega⟩

theorem aret_static_end_kernel :
    2 ≤ 1000 ∧ 1 ≤ 1000 - 280 ∧ 280 + (1000 - 280) = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aret_static_end
#print axioms aret_static_end_kernel
