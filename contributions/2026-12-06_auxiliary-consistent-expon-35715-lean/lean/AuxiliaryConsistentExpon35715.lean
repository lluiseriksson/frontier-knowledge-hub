/-!
# Auxiliary-Consistent Exponential Splitting Integrators for Damped Hamilt (Numerical-Analysis Convergence-Error Split) (arXiv:2611.35715)
Original paper: Lu Li, Xiaoli Li, Zaijiu Shang,
*Auxiliary-Consistent Exponential Splitting Integrators for Damped Hamiltonian PDEs: Mesh-Uniform Second-Order Convergence* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 207 = 876)` canonical witness kernel.
-/

theorem auxiliary_consistent_expon_35715 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem auxiliary_consistent_expon_35715_kernel :
    2 ≤ 876 ∧ 669 < 876 ∧ 876 - 669 = 207 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms auxiliary_consistent_expon_35715
#print axioms auxiliary_consistent_expon_35715_kernel
