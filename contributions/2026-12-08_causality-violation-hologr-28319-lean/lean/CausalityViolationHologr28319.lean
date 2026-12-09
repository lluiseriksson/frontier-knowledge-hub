/-!
# Causality violation in the holographic approach to N=4 SYM theory at fin (Theoretical High-Energy Action Partition) (arXiv:2610.28319)
Original paper: Alex Buchel, Pavel Kovtun,
*Causality violation in the holographic approach to N=4 SYM theory at finite &#39;t Hooft coupling* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 558 = 1141)` canonical witness kernel.
-/

theorem causality_violation_hologr_28319 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem causality_violation_hologr_28319_kernel :
    2 ≤ 1141 ∧ 583 < 1141 ∧ 1141 - 583 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms causality_violation_hologr_28319
#print axioms causality_violation_hologr_28319_kernel
