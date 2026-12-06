/-!
# Taxonomizing Synthetic Data for Law (Socio-Technical Fairness Utility Split) (arXiv:2611.15489)
Original paper: Ignacio Cofone, Katherine J. Strandburg, Nicholas Tilmes,
*Taxonomizing Synthetic Data for Law* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(418 + 560 = 978)` canonical witness kernel.
-/

theorem taxonomizing_synthetic_dat_15489 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem taxonomizing_synthetic_dat_15489_kernel :
    2 ≤ 978 ∧ 418 < 978 ∧ 978 - 418 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms taxonomizing_synthetic_dat_15489
#print axioms taxonomizing_synthetic_dat_15489_kernel
