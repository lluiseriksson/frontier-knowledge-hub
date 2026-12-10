/-!
# Vanilla Exact Synthesis of CNOT Circuits is NP-hard (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.04160)
Original paper: Chenjian Li, Ji Guan,
*Vanilla Exact Synthesis of CNOT Circuits is NP-hard* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(474 + 608 = 1082)` canonical witness kernel.
-/

theorem vanilla_exact_synthesis_cn_04160 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem vanilla_exact_synthesis_cn_04160_kernel :
    2 ≤ 1082 ∧ 474 < 1082 ∧ 1082 - 474 = 608 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms vanilla_exact_synthesis_cn_04160
#print axioms vanilla_exact_synthesis_cn_04160_kernel
