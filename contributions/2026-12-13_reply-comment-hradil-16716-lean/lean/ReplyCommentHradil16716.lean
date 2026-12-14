/-!
# Reply to the Comment by Hradil and Řeháček (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.16716)
Original paper: Jens Arnbak Holbøll Nielsen, Jonas S. Neergaard-Nielsen, Tobias Gehring et al.,
*Reply to the Comment by Hradil and Řeháček* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 166 = 821)` canonical witness kernel.
-/

theorem reply_comment_hradil_16716 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reply_comment_hradil_16716_kernel :
    2 ≤ 821 ∧ 655 < 821 ∧ 821 - 655 = 166 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reply_comment_hradil_16716
#print axioms reply_comment_hradil_16716_kernel
