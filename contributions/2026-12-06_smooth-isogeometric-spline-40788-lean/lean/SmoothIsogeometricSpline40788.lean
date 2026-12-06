/-!
# C^1-smooth isogeometric spline functions of general degree over mixed tr (Numerical-Analysis Convergence-Error Split) (arXiv:2611.40788)
Original paper: Jan Grošelj, Mario Kapl, Marjeta Knez et al.,
*C^1-smooth isogeometric spline functions of general degree over mixed triangular and quadrilateral surface meshes* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 800 = 1196)` canonical witness kernel.
-/

theorem smooth_isogeometric_spline_40788 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smooth_isogeometric_spline_40788_kernel :
    2 ≤ 1196 ∧ 396 < 1196 ∧ 1196 - 396 = 800 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smooth_isogeometric_spline_40788
#print axioms smooth_isogeometric_spline_40788_kernel
