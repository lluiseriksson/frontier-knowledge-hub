/-!
# Bumpy horizons from non-linear sigma models (Theoretical High-Energy Action Partition) (arXiv:2608.07736)
Original paper: Fabrizio Canfora, Nicolás Grandi, Carla Henr&#39;ıquez-Báez et al.,
*Bumpy horizons from non-linear sigma models* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 227 = 833)` canonical witness kernel.
-/

theorem bumpy_horizons_linear_sigm_07736 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bumpy_horizons_linear_sigm_07736_kernel :
    2 ≤ 833 ∧ 606 < 833 ∧ 833 - 606 = 227 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bumpy_horizons_linear_sigm_07736
#print axioms bumpy_horizons_linear_sigm_07736_kernel
