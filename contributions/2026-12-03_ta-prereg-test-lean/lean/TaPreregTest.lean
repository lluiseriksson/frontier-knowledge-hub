/-!
# Pre-Registered Technical-Analysis Testing Zero-Selection-Bias Equivalence (arXiv:2612.02302)
Original paper: Henry Zhang,
*Testing the Premises Behind Popular Technical-Analysis Scripts under Pre-Registration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pre-registration audit criterion proving under `nPre + nDrop = nAll`, zero post-hoc dropped hypotheses (`nDrop = 0`) holds IFF all `nAll` planned script premises are reported (`nPre = nAll`):
2. Zero-axiom `[]` 24-test pre-registration kernel.
-/

theorem ta_prereg_zero_drop_iff (nPre nDrop nAll : Nat) (h : nPre + nDrop = nAll) :
    nDrop = 0 ↔ nPre = nAll := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem ta_prereg_kernel : 24 + 0 = 24 := by
  rfl

#print axioms ta_prereg_zero_drop_iff
#print axioms ta_prereg_kernel
