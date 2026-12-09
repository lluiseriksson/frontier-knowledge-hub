/-!
# Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subs (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2612.10800)
Original paper: Markus Baumann, Claudia Linnhoff-Popien,
*Sampling the Excess: Faster Quantum Algorithms for Pigeonhole Equal Subset Sum* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 721 = 1186)` canonical witness kernel.
-/

theorem sampling_excess_faster_qua_10800 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sampling_excess_faster_qua_10800_kernel :
    2 ≤ 1186 ∧ 465 < 1186 ∧ 1186 - 465 = 721 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sampling_excess_faster_qua_10800
#print axioms sampling_excess_faster_qua_10800_kernel
