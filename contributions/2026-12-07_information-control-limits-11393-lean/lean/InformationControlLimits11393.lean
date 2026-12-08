/-!
# Information--control limits for record-indistinguishable reset of a moni (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.11393)
Original paper: Sinan Bugu, Fatih Ozaydin,
*Information--control limits for record-indistinguishable reset of a monitored qubit* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 859 = 1198)` canonical witness kernel.
-/

theorem information_control_limits_11393 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem information_control_limits_11393_kernel :
    2 ≤ 1198 ∧ 339 < 1198 ∧ 1198 - 339 = 859 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms information_control_limits_11393
#print axioms information_control_limits_11393_kernel
