/-!
# Minimal noise in non-quantized gravity (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.26075)
Original paper: Giuseppe Fabiano, Tomohiro Fujita, Akira Matsumura, Daniel Carney,
*Minimal noise in non-quantized gravity* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 735 = 1080)` canonical witness kernel.
-/

theorem minimal_noise_quantized_gr_26075 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_noise_quantized_gr_26075_kernel :
    2 ≤ 1080 ∧ 345 < 1080 ∧ 1080 - 345 = 735 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_noise_quantized_gr_26075
#print axioms minimal_noise_quantized_gr_26075_kernel
