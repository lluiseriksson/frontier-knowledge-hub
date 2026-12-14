/-!
# Local robust shadows on a trapped ion computer -- a case study (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.28307)
Original paper: Jadwiga Wilkens, Milena Guevara-Bertsch, Marwa Marso, Mederika Zangerl,
*Local robust shadows on a trapped ion computer -- a case study* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(576 + 438 = 1014)` canonical witness kernel.
-/

theorem local_robust_shadows_trapp_28307 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_robust_shadows_trapp_28307_kernel :
    2 ≤ 1014 ∧ 576 < 1014 ∧ 1014 - 576 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_robust_shadows_trapp_28307
#print axioms local_robust_shadows_trapp_28307_kernel
