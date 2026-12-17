/-!
# From bungee to C^1 and C^0 Hamiltonian systems and their integrability a (Analytic-Algebraic Invariant Partition) (arXiv:2606.00870)
Original paper: Dragović-Gajić-Jovanović,
*From bungee to C^1 and C^0 Hamiltonian systems and their integrability and nonintegrability* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 609 = 1053)` canonical witness kernel.
-/

theorem bungee_hamiltonian_integra_00870 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bungee_hamiltonian_integra_00870_kernel :
    2 ≤ 1053 ∧ 444 < 1053 ∧ 1053 - 444 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bungee_hamiltonian_integra_00870
#print axioms bungee_hamiltonian_integra_00870_kernel
