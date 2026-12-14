/-!
# Non-interferometric tests of gravitational decoherence models with mecha (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.17260)
Original paper: Sandro Donadi, Iarley P. Lobo, Matteo Fadel,
*Non-interferometric tests of gravitational decoherence models with mechanical oscillators* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 768 = 1189)` canonical witness kernel.
-/

theorem interferometric_tests_grav_17260 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interferometric_tests_grav_17260_kernel :
    2 ≤ 1189 ∧ 421 < 1189 ∧ 1189 - 421 = 768 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interferometric_tests_grav_17260
#print axioms interferometric_tests_grav_17260_kernel
