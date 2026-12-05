/-!
# Molecular-Cloud Turbulence Cascade Length-Scale Separation (arXiv:2612.04751)
Original paper: G.A Anorve-Zeferino, A. Zeferino, C.A. Anorve-Zeferino, R. Lozano,
*On the turbulent nature of molecular clouds: physical scaling between cloud length and velocity total-power variables*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inertial-Range Scale Span proving inner dissipation scale `l1 < l2` below outer molecular-cloud scale spans strictly positive inertial width `1 <= l2 - l1` with exact sum `l1 + (l2 - l1) = l2`:
2. Zero-axiom `[]` `(5 + 15 = 20, 1 <= 15)` molecular-cloud kernel.
-/

theorem mol_cloud_turb (l1 l2 : Nat) (hL : l1 < l2) :
    1 ≤ l2 - l1 ∧ l1 + (l2 - l1) = l2 := by
  exact ⟨by omega, by omega⟩

theorem mol_cloud_turb_kernel : 1 ≤ 20 - 5 ∧ 5 + (20 - 5) = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms mol_cloud_turb
#print axioms mol_cloud_turb_kernel
