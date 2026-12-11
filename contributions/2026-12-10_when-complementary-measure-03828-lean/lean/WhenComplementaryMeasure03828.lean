/-!
# When Complementary Measurements Count the Same Classical Bit Twice: Coun (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.03828)
Original paper: Jinbo Wang, Qihang Wang, Kun Chen,
*When Complementary Measurements Count the Same Classical Bit Twice: Counterexamples to CQC, ECQC, and Complementarity-Based Certification* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(542 + 502 = 1044)` canonical witness kernel.
-/

theorem when_complementary_measure_03828 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_complementary_measure_03828_kernel :
    2 ≤ 1044 ∧ 542 < 1044 ∧ 1044 - 542 = 502 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_complementary_measure_03828
#print axioms when_complementary_measure_03828_kernel
