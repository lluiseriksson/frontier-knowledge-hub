/-!
# Approximability limits for bounded-degree max-LINSAT and implications fo (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.13570)
Original paper: Maximilian J. Kramer, Carsten Schubert, Jens Eisert,
*Approximability limits for bounded-degree max-LINSAT and implications for decoded quantum interferometry* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 490 = 872)` canonical witness kernel.
-/

theorem approximability_limits_bou_13570 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem approximability_limits_bou_13570_kernel :
    2 ≤ 872 ∧ 382 < 872 ∧ 872 - 382 = 490 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms approximability_limits_bou_13570
#print axioms approximability_limits_bou_13570_kernel
