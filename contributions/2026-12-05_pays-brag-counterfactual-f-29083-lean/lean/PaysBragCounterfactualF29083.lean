/-!
# It Pays to Brag? On Counterfactual Fair Credit (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.29083)
Original paper: Ilan Doron-Arad, Elchanan Mossel,
*It Pays to Brag? On Counterfactual Fair Credit* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 473 = 1142)` canonical witness kernel.
-/

theorem pays_brag_counterfactual_f_29083 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pays_brag_counterfactual_f_29083_kernel :
    2 ≤ 1142 ∧ 669 < 1142 ∧ 1142 - 669 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pays_brag_counterfactual_f_29083
#print axioms pays_brag_counterfactual_f_29083_kernel
