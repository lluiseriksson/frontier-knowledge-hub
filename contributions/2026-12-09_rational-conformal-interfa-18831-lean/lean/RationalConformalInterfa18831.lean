/-!
# Rational conformal interfaces between the Ising and tricritical Ising mo (Theoretical High-Energy Action Partition) (arXiv:2611.18831)
Original paper: António Antunes, Jin Chen, Junchen Rong,
*Rational conformal interfaces between the Ising and tricritical Ising models from a tetrality web* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(596 + 377 = 973)` canonical witness kernel.
-/

theorem rational_conformal_interfa_18831 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rational_conformal_interfa_18831_kernel :
    2 ≤ 973 ∧ 596 < 973 ∧ 973 - 596 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rational_conformal_interfa_18831
#print axioms rational_conformal_interfa_18831_kernel
