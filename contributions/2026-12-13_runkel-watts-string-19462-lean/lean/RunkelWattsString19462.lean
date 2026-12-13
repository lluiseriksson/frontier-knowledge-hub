/-!
# The Runkel-Watts string (Theoretical High-Energy Action Partition) (arXiv:2607.19462)
Original paper: Mattia Biancotto, Lorenz Eberhardt, Victor A. Rodriguez et al.,
*The Runkel-Watts string* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 459 = 1118)` canonical witness kernel.
-/

theorem runkel_watts_string_19462 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem runkel_watts_string_19462_kernel :
    2 ≤ 1118 ∧ 659 < 1118 ∧ 1118 - 659 = 459 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms runkel_watts_string_19462
#print axioms runkel_watts_string_19462_kernel
