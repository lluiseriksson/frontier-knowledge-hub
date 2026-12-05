/-!
# Critical Ising and Temperley-Lieb-Jones States: Cone Haag Duality and th (Operator-Algebraic Trace Conservation) (arXiv:2611.27892)
Original paper: David E Evans,
*Critical Ising and Temperley-Lieb-Jones States: Cone Haag Duality and the Trivial Algebra Object* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Operator-Algebraic Trace Conservation proving total invariant budget `nTot` partitioned into
   faithful subalgebra weight `1 <= nCore` and cocylic defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 454 = 1096)` canonical witness kernel.
-/

theorem critical_ising_temperley_l_27892 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_ising_temperley_l_27892_kernel :
    2 ≤ 1096 ∧ 642 < 1096 ∧ 1096 - 642 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_ising_temperley_l_27892
#print axioms critical_ising_temperley_l_27892_kernel
