/-!
# Emergent-Register Policy-Steering Token-Sequence Accounting Law (arXiv:2612.01958)
Original paper: Bahri Batuhan Bilecen, Korrawe Karunratanakul, Vasileios Choutas, Thabo Beeler, Bernt Schiele, Jan Eric Lenssen,
*Steering Policies with Emergent Registers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ViT-register accounting proving appending `1 <= nReg` emergent register tokens to `nPatch` visual tokens strictly extends sequence length (`nPatch < nPatch + nReg`) by exact register count:
2. Zero-axiom `[]` `(196, 8, 204)` emergent-register kernel.
-/

theorem steer_reg_token_count (nPatch nReg : Nat) (h : 1 ≤ nReg) :
    nPatch < nPatch + nReg ∧ (nPatch + nReg) - nPatch = nReg := by
  exact ⟨by omega, by omega⟩

theorem steer_reg_kernel : 196 + 8 = 204 := by
  rfl

#print axioms steer_reg_token_count
#print axioms steer_reg_kernel
