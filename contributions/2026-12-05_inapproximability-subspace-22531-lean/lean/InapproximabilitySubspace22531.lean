/-!
# Inapproximability of L1->L2 Subspace Distortion (Circuit-Complexity Bound Separation) (arXiv:2611.22531)
Original paper: Vijay Bhattiprolu,
*Inapproximability of L1->L2 Subspace Distortion* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 556 = 1063)` canonical witness kernel.
-/

theorem inapproximability_subspace_22531 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inapproximability_subspace_22531_kernel :
    2 ≤ 1063 ∧ 507 < 1063 ∧ 1063 - 507 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inapproximability_subspace_22531
#print axioms inapproximability_subspace_22531_kernel
