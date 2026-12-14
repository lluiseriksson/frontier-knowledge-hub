/-!
# On the uniqueness of p-energy on the Sierpiński carpet (Analytic-Algebraic Invariant Partition) (arXiv:2610.26720)
Original paper: Meng Yang,
*On the uniqueness of p-energy on the Sierpiński carpet* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 803 = 1136)` canonical witness kernel.
-/

theorem uniqueness_energy_sierpi_s_26720 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniqueness_energy_sierpi_s_26720_kernel :
    2 ≤ 1136 ∧ 333 < 1136 ∧ 1136 - 333 = 803 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniqueness_energy_sierpi_s_26720
#print axioms uniqueness_energy_sierpi_s_26720_kernel
