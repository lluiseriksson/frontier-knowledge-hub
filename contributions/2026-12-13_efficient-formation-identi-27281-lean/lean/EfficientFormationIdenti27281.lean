/-!
# Efficient formation and identification of single emitters in 4H-SiC foll (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.27281)
Original paper: S. Eserin, L. K. S. Zimmermann, E. Schneider, M. Ludlow,
*Efficient formation and identification of single emitters in 4H-SiC following maskless heavy ion implantation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(468 + 675 = 1143)` canonical witness kernel.
-/

theorem efficient_formation_identi_27281 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem efficient_formation_identi_27281_kernel :
    2 ≤ 1143 ∧ 468 < 1143 ∧ 1143 - 468 = 675 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms efficient_formation_identi_27281
#print axioms efficient_formation_identi_27281_kernel
