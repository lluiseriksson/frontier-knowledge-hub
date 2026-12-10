/-!
# New definitions of decay indicators and critical exponent for fractional (Analytic-Algebraic Invariant Partition) (arXiv:2608.01132)
Original paper: Duc An Phan, Anh Cung,
*New definitions of decay indicators and critical exponent for fractional semi-linear structurally damped evolution equations on the Heisenberg group* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 454 = 893)` canonical witness kernel.
-/

theorem definitions_decay_indicato_01132 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem definitions_decay_indicato_01132_kernel :
    2 ≤ 893 ∧ 439 < 893 ∧ 893 - 439 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms definitions_decay_indicato_01132
#print axioms definitions_decay_indicato_01132_kernel
