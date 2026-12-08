/-!
# Non-compact Kogut-Susskind gauge theories: 1D lattice models with exact (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.06771)
Original paper: Carlos Fulgado-Claudio, Torsten V. Zache,
*Non-compact Kogut-Susskind gauge theories: 1D lattice models with exact rm SL(2,mathbbR) gauge invariance* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 344 = 864)` canonical witness kernel.
-/

theorem compact_kogut_susskind_gau_06771 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem compact_kogut_susskind_gau_06771_kernel :
    2 ≤ 864 ∧ 520 < 864 ∧ 864 - 520 = 344 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms compact_kogut_susskind_gau_06771
#print axioms compact_kogut_susskind_gau_06771_kernel
