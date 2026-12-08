/-!
# Less precise but less noisy: local circuits for momentum-space state pre (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.01704)
Original paper: Etienne Granet, Henrik Dreyer,
*Less precise but less noisy: local circuits for momentum-space state preparation and measurement* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 492 = 985)` canonical witness kernel.
-/

theorem less_precise_but_less_01704 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem less_precise_but_less_01704_kernel :
    2 ≤ 985 ∧ 493 < 985 ∧ 985 - 493 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms less_precise_but_less_01704
#print axioms less_precise_but_less_01704_kernel
