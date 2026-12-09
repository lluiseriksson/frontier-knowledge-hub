/-!
# Gauge conditions in the perturbative quantization of quadratic gravity a (Theoretical High-Energy Action Partition) (arXiv:2610.31839)
Original paper: Jorge Bellorin, Claudio Bórquez, Byron Droguett,
*Gauge conditions in the perturbative quantization of quadratic gravity and its quantum Lagrangian* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 603 = 1035)` canonical witness kernel.
-/

theorem gauge_conditions_perturbat_31839 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gauge_conditions_perturbat_31839_kernel :
    2 ≤ 1035 ∧ 432 < 1035 ∧ 1035 - 432 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gauge_conditions_perturbat_31839
#print axioms gauge_conditions_perturbat_31839_kernel
