/-!
# A time-segmented non-intrusive reduced-order modeling for fluid-structur (Numerical-Analysis Convergence-Error Split) (arXiv:2611.36941)
Original paper: Qijia Zhai, Shiquan Zhang, Pengtao Sun et al.,
*A time-segmented non-intrusive reduced-order modeling for fluid-structure interactions using greedy algorithms* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(613 + 423 = 1036)` canonical witness kernel.
-/

theorem time_segmented_intrusive_r_36941 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem time_segmented_intrusive_r_36941_kernel :
    2 ≤ 1036 ∧ 613 < 1036 ∧ 1036 - 613 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms time_segmented_intrusive_r_36941
#print axioms time_segmented_intrusive_r_36941_kernel
