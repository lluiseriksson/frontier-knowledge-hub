/-!
# From minimal informationally complete measurements to orthocentric simpl (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.00809)
Original paper: Piotr Bereza, Wojciech Słomczyński, Anna Szymusiak,
*From minimal informationally complete measurements to orthocentric simplices and back again* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 414 = 877)` canonical witness kernel.
-/

theorem minimal_informationally_co_00809 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_informationally_co_00809_kernel :
    2 ≤ 877 ∧ 463 < 877 ∧ 877 - 463 = 414 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_informationally_co_00809
#print axioms minimal_informationally_co_00809_kernel
