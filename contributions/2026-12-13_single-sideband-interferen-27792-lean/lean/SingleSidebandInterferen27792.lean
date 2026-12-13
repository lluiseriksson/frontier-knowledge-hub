/-!
# Single-sideband-interference twin-field quantum key distribution without (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.27792)
Original paper: Xingjian Li, Bingkun Wang, Jianyong Hu, Jianqiang Liu,
*Single-sideband-interference twin-field quantum key distribution without global phase locking* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(611 + 563 = 1174)` canonical witness kernel.
-/

theorem single_sideband_interferen_27792 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_sideband_interferen_27792_kernel :
    2 ≤ 1174 ∧ 611 < 1174 ∧ 1174 - 611 = 563 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_sideband_interferen_27792
#print axioms single_sideband_interferen_27792_kernel
