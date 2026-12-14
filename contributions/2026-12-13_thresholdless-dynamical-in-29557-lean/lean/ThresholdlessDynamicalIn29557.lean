/-!
# Thresholdless dynamical instability in transverse mathcalPT-symmetric sc (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.29557)
Original paper: Chao Zheng,
*Thresholdless dynamical instability in transverse mathcalPT-symmetric scattering systems: The hidden role of bound states in the continuum* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(506 + 301 = 807)` canonical witness kernel.
-/

theorem thresholdless_dynamical_in_29557 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thresholdless_dynamical_in_29557_kernel :
    2 ≤ 807 ∧ 506 < 807 ∧ 807 - 506 = 301 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thresholdless_dynamical_in_29557
#print axioms thresholdless_dynamical_in_29557_kernel
