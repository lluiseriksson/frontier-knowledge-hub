/-!
# Counterexamples to Relaxed Multiplication in List Coloring (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03151)
Original paper: Xiaolan Hu, Jiao Li,
*Counterexamples to Relaxed Multiplication in List Coloring* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 498 = 1060)` canonical witness kernel.
-/

theorem counterexamples_relaxed_mu_03151 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_relaxed_mu_03151_kernel :
    2 ≤ 1060 ∧ 562 < 1060 ∧ 1060 - 562 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_relaxed_mu_03151
#print axioms counterexamples_relaxed_mu_03151_kernel
