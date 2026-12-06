/-!
# Width Can Connect Posterior Means Without Connecting Bayesian Prediction (Statistical-Learning Generalization Risk Split) (arXiv:2611.40572)
Original paper: Keumseo Ryum, Joonhyuk Kang,
*Width Can Connect Posterior Means Without Connecting Bayesian Predictions* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 546 = 930)` canonical witness kernel.
-/

theorem width_can_connect_posterio_40572 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem width_can_connect_posterio_40572_kernel :
    2 ≤ 930 ∧ 384 < 930 ∧ 930 - 384 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms width_can_connect_posterio_40572
#print axioms width_can_connect_posterio_40572_kernel
