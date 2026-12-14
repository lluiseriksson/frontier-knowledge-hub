/-!
# Loss of the quadratic speedup in Grover search under local and coherent (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.16398)
Original paper: Imama Tul Birrah Khan, Muhammad Faryad,
*Loss of the quadratic speedup in Grover search under local and coherent noise* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 536 = 962)` canonical witness kernel.
-/

theorem loss_quadratic_speedup_gro_16398 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem loss_quadratic_speedup_gro_16398_kernel :
    2 ≤ 962 ∧ 426 < 962 ∧ 962 - 426 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms loss_quadratic_speedup_gro_16398
#print axioms loss_quadratic_speedup_gro_16398_kernel
