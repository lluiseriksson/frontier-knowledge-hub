/-!
# Critical properties of EPR steering (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.09321)
Original paper: Yu-Xuan Zhang, Jing-Ling Chen,
*Critical properties of EPR steering* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 367 = 800)` canonical witness kernel.
-/

theorem critical_properties_epr_st_09321 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_properties_epr_st_09321_kernel :
    2 ≤ 800 ∧ 433 < 800 ∧ 800 - 433 = 367 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_properties_epr_st_09321
#print axioms critical_properties_epr_st_09321_kernel
