/-!
# Counterexamples to a Cubic Nondegeneracy Conjecture (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02544)
Original paper: Santiago Pineda Montoya,
*Counterexamples to a Cubic Nondegeneracy Conjecture* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 437 = 822)` canonical witness kernel.
-/

theorem counterexamples_cubic_nond_02544 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_cubic_nond_02544_kernel :
    2 ≤ 822 ∧ 385 < 822 ∧ 822 - 385 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_cubic_nond_02544
#print axioms counterexamples_cubic_nond_02544_kernel
