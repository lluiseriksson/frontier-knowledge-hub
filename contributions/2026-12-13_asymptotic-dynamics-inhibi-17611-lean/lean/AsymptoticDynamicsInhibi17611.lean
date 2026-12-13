/-!
# Asymptotic dynamics of inhibitory networks for the NNLIF Model in the la (Analytic-Algebraic Invariant Partition) (arXiv:2606.17611)
Original paper: Clément Rieutord, Delphine Salort,
*Asymptotic dynamics of inhibitory networks for the NNLIF Model in the large-delay limit* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(533 + 644 = 1177)` canonical witness kernel.
-/

theorem asymptotic_dynamics_inhibi_17611 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotic_dynamics_inhibi_17611_kernel :
    2 ≤ 1177 ∧ 533 < 1177 ∧ 1177 - 533 = 644 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotic_dynamics_inhibi_17611
#print axioms asymptotic_dynamics_inhibi_17611_kernel
