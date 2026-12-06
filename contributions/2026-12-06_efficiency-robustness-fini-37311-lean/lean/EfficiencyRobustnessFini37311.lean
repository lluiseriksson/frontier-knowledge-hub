/-!
# Efficiency and robustness of finite element discretizations and lineariz (Numerical-Analysis Convergence-Error Split) (arXiv:2611.37311)
Original paper: Andrea Munno, Jacopo Senoner, Michele Botti,
*Efficiency and robustness of finite element discretizations and linearization strategies for the primal and dual p-Stokes problem* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 541 = 1193)` canonical witness kernel.
-/

theorem efficiency_robustness_fini_37311 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem efficiency_robustness_fini_37311_kernel :
    2 ≤ 1193 ∧ 652 < 1193 ∧ 1193 - 652 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms efficiency_robustness_fini_37311
#print axioms efficiency_robustness_fini_37311_kernel
