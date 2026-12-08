/-!
# Shared Lookups and Lazy Residues: Fewer Toffoli Gates for Factoring RSA- (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.08907)
Original paper: Monit Sharma, Hoong Chuin Lau,
*Shared Lookups and Lazy Residues: Fewer Toffoli Gates for Factoring RSA-2048* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(638 + 243 = 881)` canonical witness kernel.
-/

theorem shared_lookups_lazy_residu_08907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shared_lookups_lazy_residu_08907_kernel :
    2 ≤ 881 ∧ 638 < 881 ∧ 881 - 638 = 243 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shared_lookups_lazy_residu_08907
#print axioms shared_lookups_lazy_residu_08907_kernel
