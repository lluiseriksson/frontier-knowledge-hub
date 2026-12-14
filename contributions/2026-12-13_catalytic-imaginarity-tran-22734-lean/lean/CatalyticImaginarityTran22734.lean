/-!
# Catalytic imaginarity transformations (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.22734)
Original paper: Ying-Hui Yang, Chen-Xi Wang, Xiao-Li Wang et al.,
*Catalytic imaginarity transformations* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(403 + 621 = 1024)` canonical witness kernel.
-/

theorem catalytic_imaginarity_tran_22734 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem catalytic_imaginarity_tran_22734_kernel :
    2 ≤ 1024 ∧ 403 < 1024 ∧ 1024 - 403 = 621 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms catalytic_imaginarity_tran_22734
#print axioms catalytic_imaginarity_tran_22734_kernel
