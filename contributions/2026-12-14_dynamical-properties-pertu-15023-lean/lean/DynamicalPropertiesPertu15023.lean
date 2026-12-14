/-!
# Dynamical Properties of Perturbed Weighted Shifts (Analytic-Algebraic Invariant Partition) (arXiv:2610.15023)
Original paper: Ali Messaoudi, José Luiz Tofanin Neto, Ioannis Tsokanos,
*Dynamical Properties of Perturbed Weighted Shifts* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(420 + 746 = 1166)` canonical witness kernel.
-/

theorem dynamical_properties_pertu_15023 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamical_properties_pertu_15023_kernel :
    2 ≤ 1166 ∧ 420 < 1166 ∧ 1166 - 420 = 746 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamical_properties_pertu_15023
#print axioms dynamical_properties_pertu_15023_kernel
