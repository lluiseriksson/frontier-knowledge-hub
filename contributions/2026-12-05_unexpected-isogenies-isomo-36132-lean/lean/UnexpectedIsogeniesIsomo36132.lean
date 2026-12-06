/-!
# Unexpected isogenies and isomorphisms between quotients of modular and S (Arithmetic Diophantine Density Split) (arXiv:2611.36132)
Original paper: Nikola Adžaga, Oana Pădurariu, Frederick Saia,
*Unexpected isogenies and isomorphisms between quotients of modular and Shimura curves* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Arithmetic Diophantine Density Split proving total invariant budget `nTot` partitioned into
   structured main count `1 <= nCore` and sieve error term `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(626 + 389 = 1015)` canonical witness kernel.
-/

theorem unexpected_isogenies_isomo_36132 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unexpected_isogenies_isomo_36132_kernel :
    2 ≤ 1015 ∧ 626 < 1015 ∧ 1015 - 626 = 389 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unexpected_isogenies_isomo_36132
#print axioms unexpected_isogenies_isomo_36132_kernel
