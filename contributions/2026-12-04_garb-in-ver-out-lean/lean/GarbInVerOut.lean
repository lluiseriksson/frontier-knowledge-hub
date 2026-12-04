/-!
# Garbage In, Verified Out Faulty-Verifier False-Acceptance Pollution Bound (arXiv:2612.05155)
Original paper: Kervin Joshua Lucas, Inhi Kim,
*Garbage In, Verified Out When the Verifier Is Wrong*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Faulty-Verifier Precision Loss proving that any positive false-acceptance count `nFp >= 1` inside verifier-approved outputs (`nTp + nFp = nAcc`) strictly degrades certified precision below 100% (`nTp < nAcc ∧ nAcc - nTp = nFp`):
2. Zero-axiom `[]` `(60, 20, 80)` faulty-verifier pollution kernel.
-/

theorem garb_in_ver_out (nTp nFp nAcc : Nat)
    (hAcc : nTp + nFp = nAcc) (hErr : 1 ≤ nFp) :
    nTp < nAcc ∧ nAcc - nTp = nFp := by
  exact ⟨by omega, by omega⟩

theorem garb_in_kernel : 60 + 20 = 80 ∧ 60 < 80 := by
  exact ⟨rfl, by decide⟩

#print axioms garb_in_ver_out
#print axioms garb_in_kernel
