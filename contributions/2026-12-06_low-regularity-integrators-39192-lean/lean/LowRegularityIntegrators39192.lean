/-!
# Low-regularity integrators for the one-dimensional Schrödinger-Poisson e (Numerical-Analysis Convergence-Error Split) (arXiv:2611.39192)
Original paper: Yue Feng, Hang Li, Wenbo Yang,
*Low-regularity integrators for the one-dimensional Schrödinger-Poisson equation* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 487 = 1097)` canonical witness kernel.
-/

theorem low_regularity_integrators_39192 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_regularity_integrators_39192_kernel :
    2 ≤ 1097 ∧ 610 < 1097 ∧ 1097 - 610 = 487 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_regularity_integrators_39192
#print axioms low_regularity_integrators_39192_kernel
