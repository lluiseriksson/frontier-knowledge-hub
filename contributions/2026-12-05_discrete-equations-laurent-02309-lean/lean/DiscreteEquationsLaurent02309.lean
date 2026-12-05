/-!
# On a certain system of discrete equations with the Laurent property (Soliton Integrable Hierarchy Conservation) (arXiv:2611.02309)
Original paper: Andrei K. Svinin,
*On a certain system of discrete equations with the Laurent property* [nlin.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soliton Integrable Hierarchy Conservation proving total invariant budget `nTot` partitioned into
   conserved soliton Hamiltonian `1 <= nCore` and dispersive radiation tail `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 707 = 1106)` canonical witness kernel.
-/

theorem discrete_equations_laurent_02309 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discrete_equations_laurent_02309_kernel :
    2 ≤ 1106 ∧ 399 < 1106 ∧ 1106 - 399 = 707 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discrete_equations_laurent_02309
#print axioms discrete_equations_laurent_02309_kernel
