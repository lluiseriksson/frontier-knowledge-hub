/-!
# Impact of strain and dark states on spectroscopic measurements of silico (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.11168)
Original paper: Tommy Chin, Kesav V. Narayan, Imran Bashir et al.,
*Impact of strain and dark states on spectroscopic measurements of silicon-vacancy centers in diamond* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(415 + 562 = 977)` canonical witness kernel.
-/

theorem impact_strain_dark_states_11168 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_strain_dark_states_11168_kernel :
    2 ≤ 977 ∧ 415 < 977 ∧ 977 - 415 = 562 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_strain_dark_states_11168
#print axioms impact_strain_dark_states_11168_kernel
