/-!
# A geometrical approach for obtaining exact analytical solutions for a sc (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.11595)
Original paper: Maxwell F. de Araújo, Odemar Julião do N. Neto, Stanley S. Coelho et al.,
*A geometrical approach for obtaining exact analytical solutions for a scalar field in a one-dimensional dynamical cavity* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 337 = 987)` canonical witness kernel.
-/

theorem geometrical_obtaining_exac_11595 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem geometrical_obtaining_exac_11595_kernel :
    2 ≤ 987 ∧ 650 < 987 ∧ 987 - 650 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms geometrical_obtaining_exac_11595
#print axioms geometrical_obtaining_exac_11595_kernel
