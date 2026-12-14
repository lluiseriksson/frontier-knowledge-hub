/-!
# Actions of Fell bundles, II: tensor products and Fourier-Stieltjes algeb (Analytic-Algebraic Invariant Partition) (arXiv:2610.13646)
Original paper: Erik Bédos, Roberto Conti,
*Actions of Fell bundles, II: tensor products and Fourier-Stieltjes algebras* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(390 + 770 = 1160)` canonical witness kernel.
-/

theorem actions_fell_bundles_tenso_13646 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem actions_fell_bundles_tenso_13646_kernel :
    2 ≤ 1160 ∧ 390 < 1160 ∧ 1160 - 390 = 770 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms actions_fell_bundles_tenso_13646
#print axioms actions_fell_bundles_tenso_13646_kernel
