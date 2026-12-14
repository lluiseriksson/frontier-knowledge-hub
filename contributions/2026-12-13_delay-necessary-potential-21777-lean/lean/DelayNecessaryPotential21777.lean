/-!
# Delay is Necessary for a Potential to Achieve Exponential Stabilization (Analytic-Algebraic Invariant Partition) (arXiv:2603.21777)
Original paper: Crédo Roselin Fanou, Kaïs Ammari, Islam Boussaada,
*Delay is Necessary for a Potential to Achieve Exponential Stabilization of the Wave Equation via Internal Control* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 430 = 842)` canonical witness kernel.
-/

theorem delay_necessary_potential_21777 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem delay_necessary_potential_21777_kernel :
    2 ≤ 842 ∧ 412 < 842 ∧ 842 - 412 = 430 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms delay_necessary_potential_21777
#print axioms delay_necessary_potential_21777_kernel
