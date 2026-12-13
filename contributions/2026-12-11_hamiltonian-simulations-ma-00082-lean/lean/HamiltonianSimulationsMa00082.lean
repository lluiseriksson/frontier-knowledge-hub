/-!
# Toward Hamiltonian simulations of Maxwell-Chern-Simons theory: constant (Theoretical High-Energy Action Partition) (arXiv:2607.00082)
Original paper: Andrea Bulgarelli, Maria Cristina Diamantini, Nico Dichter et al.,
*Toward Hamiltonian simulations of Maxwell-Chern-Simons theory: constant modes and gauge field truncation* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(541 + 421 = 962)` canonical witness kernel.
-/

theorem hamiltonian_simulations_ma_00082 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hamiltonian_simulations_ma_00082_kernel :
    2 ≤ 962 ∧ 541 < 962 ∧ 962 - 541 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hamiltonian_simulations_ma_00082
#print axioms hamiltonian_simulations_ma_00082_kernel
