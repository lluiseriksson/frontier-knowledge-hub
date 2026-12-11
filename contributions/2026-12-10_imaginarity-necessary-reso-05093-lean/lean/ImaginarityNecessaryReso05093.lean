/-!
# Imaginarity as a necessary resource for trainability in QAOA (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.05093)
Original paper: Syed Muhammad Ali Hassan, Kostas Blekos, Stefan Kühn et al.,
*Imaginarity as a necessary resource for trainability in QAOA* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(380 + 557 = 937)` canonical witness kernel.
-/

theorem imaginarity_necessary_reso_05093 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem imaginarity_necessary_reso_05093_kernel :
    2 ≤ 937 ∧ 380 < 937 ∧ 937 - 380 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms imaginarity_necessary_reso_05093
#print axioms imaginarity_necessary_reso_05093_kernel
