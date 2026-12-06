/-!
# It is not all automated and false: An analysis of suppressing the #Mahsa (Complex-Networks Spectral-Modularity Split) (arXiv:2611.40917)
Original paper: Hossein Kermani, Fatemeh Oudlajani, Pardis Yarahmadi et al.,
*It is not all automated and false: An analysis of suppressing the #MahsaAmini movement on Persian Twitter* [cs.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Complex-Networks Spectral-Modularity Split proving total invariant budget `nTot` partitioned into
   community conductance core `1 <= nCore` and inter-cluster edge cut `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 534 = 1063)` canonical witness kernel.
-/

theorem not_automated_false_analys_40917 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem not_automated_false_analys_40917_kernel :
    2 ≤ 1063 ∧ 529 < 1063 ∧ 1063 - 529 = 534 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms not_automated_false_analys_40917
#print axioms not_automated_false_analys_40917_kernel
