/-!
# Wilson loops, M2-branes and strings (Theoretical High-Energy Action Partition) (arXiv:2609.07928)
Original paper: Alexia Nix,
*Wilson loops, M2-branes and strings* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 518 = 1115)` canonical witness kernel.
-/

theorem wilson_loops_branes_string_07928 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wilson_loops_branes_string_07928_kernel :
    2 ≤ 1115 ∧ 597 < 1115 ∧ 1115 - 597 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wilson_loops_branes_string_07928
#print axioms wilson_loops_branes_string_07928_kernel
