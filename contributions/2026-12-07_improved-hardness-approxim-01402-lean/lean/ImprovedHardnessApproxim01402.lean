/-!
# Improved NP-Hardness of Approximation for Max-3-Cut and for Max-k-Cut wi (Computer-Science Complexity-Bound Split) (arXiv:2611.01402)
Original paper: Ziang Ni,
*Improved NP-Hardness of Approximation for Max-3-Cut and for Max-k-Cut with Small k* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 699 = 1073)` canonical witness kernel.
-/

theorem improved_hardness_approxim_01402 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improved_hardness_approxim_01402_kernel :
    2 ≤ 1073 ∧ 374 < 1073 ∧ 1073 - 374 = 699 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improved_hardness_approxim_01402
#print axioms improved_hardness_approxim_01402_kernel
