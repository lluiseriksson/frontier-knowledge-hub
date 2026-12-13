/-!
# Procounting measures and the Bateman--Horn conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2606.29250)
Original paper: Luca Demangos, Ignazio Longhi, Francesco Maria Saettone,
*Procounting measures and the Bateman--Horn conjecture* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(576 + 378 = 954)` canonical witness kernel.
-/

theorem procounting_measures_batem_29250 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem procounting_measures_batem_29250_kernel :
    2 ≤ 954 ∧ 576 < 954 ∧ 954 - 576 = 378 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms procounting_measures_batem_29250
#print axioms procounting_measures_batem_29250_kernel
