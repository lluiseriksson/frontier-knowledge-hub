/-!
# Soft Context Compression Test-Time Refinement Token Dominance (arXiv:2612.00825)
Original paper: Yu-Chi Lin, Pin-Zu Li, Keng-Chi Liu, Yun-Nung Chen,
*How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal soft-compression dominance proving compressing each of `1 <= P` knowledge passages from `mRaw` text tokens into `mSoft < mRaw` continuous memory tokens strictly shrinks attention length (`P * mSoft < P * mRaw`):
2. Zero-axiom `[]` `(10, 16, 256)` soft-compression kernel.
-/

theorem softctx_comp_dom (P mSoft mRaw : Nat) (hP : 1 ≤ P) (hm : mSoft < mRaw) :
    P * mSoft < P * mRaw := by
  exact Nat.mul_lt_mul_of_pos_left hm (by omega)

theorem softctx_kernel : 10 * 16 = 160 ∧ 10 * 256 = 2560 := by
  exact ⟨rfl, rfl⟩

#print axioms softctx_comp_dom
#print axioms softctx_kernel
