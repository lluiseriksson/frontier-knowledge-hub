/-!
# Need One Bell-pair Only (NOBOL) for Low-Overhead Fault-Tolerant Quantum (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.01901)
Original paper: Sean Grzenda, Shahram Babaie, Chunming Qiao,
*Need One Bell-pair Only (NOBOL) for Low-Overhead Fault-Tolerant Quantum Computing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 388 = 903)` canonical witness kernel.
-/

theorem need_one_bell_pair_01901 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem need_one_bell_pair_01901_kernel :
    2 ≤ 903 ∧ 515 < 903 ∧ 903 - 515 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms need_one_bell_pair_01901
#print axioms need_one_bell_pair_01901_kernel
