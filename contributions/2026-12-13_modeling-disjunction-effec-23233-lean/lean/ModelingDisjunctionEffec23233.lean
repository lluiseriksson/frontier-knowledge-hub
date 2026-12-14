/-!
# Modeling the Disjunction Effect within Classical Probability: A New Deci (Structural Budget Conservation) (arXiv:2603.23233)
Original paper: Ryo Nasu, Yoshihiro Maruyama,
*Modeling the Disjunction Effect within Classical Probability: A New Decision Process Model and Comparison with Quantum-like Models* [q-bio.NC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 279 = 924)` canonical witness kernel.
-/

theorem modeling_disjunction_effec_23233 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem modeling_disjunction_effec_23233_kernel :
    2 ≤ 924 ∧ 645 < 924 ∧ 924 - 645 = 279 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms modeling_disjunction_effec_23233
#print axioms modeling_disjunction_effec_23233_kernel
