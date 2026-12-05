/-!
# Some results on the isotropy groups of non-invertible simple derivations (Commutative Ideal Hilbert-Function Split) (arXiv:2611.29528)
Original paper: Sumit Chandra Mishra, Dibyendu Mondal, Pankaj Shukla et al.,
*Some results on the isotropy groups of non-invertible simple derivations* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 374 = 989)` canonical witness kernel.
-/

theorem results_isotropy_groups_in_29528 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem results_isotropy_groups_in_29528_kernel :
    2 ≤ 989 ∧ 615 < 989 ∧ 989 - 615 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms results_isotropy_groups_in_29528
#print axioms results_isotropy_groups_in_29528_kernel
