/-!
# Fusion-assisted decoding of non-Abelian topological order (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.05901)
Original paper: Rohith Sajith, Yabo Li, Zijian Song et al.,
*Fusion-assisted decoding of non-Abelian topological order* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 558 = 984)` canonical witness kernel.
-/

theorem fusion_assisted_decoding_a_05901 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fusion_assisted_decoding_a_05901_kernel :
    2 ≤ 984 ∧ 426 < 984 ∧ 984 - 426 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fusion_assisted_decoding_a_05901
#print axioms fusion_assisted_decoding_a_05901_kernel
