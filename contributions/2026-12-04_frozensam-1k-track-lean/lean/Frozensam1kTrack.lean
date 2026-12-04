/-!
# Frozen-SAM Multi-Object Tracking Backbone Amortization Dominance (arXiv:2612.01656)
Original paper: Kaining Ying, Henghui Ding,
*Tracking over a Thousand Objects with Frozen SAM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shared-encoder amortization proving encoding a frame once (`1 <= cEnc`) and decoding `2 <= N` tracked objects strictly beats per-object full encoding (`cEnc + N * cDec < N * (cEnc + cDec)`):
2. Zero-axiom `[]` `(500, 1000, 2)` Frozen-SAM kernel.
-/

theorem frozensam_amort_dom (cEnc N cDec : Nat) (he : 1 ≤ cEnc) (hN : 2 ≤ N) :
    cEnc + N * cDec < N * (cEnc + cDec) := by
  rw [Nat.mul_add]
  have h1 : 1 * cEnc < N * cEnc := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  omega

theorem frozensam_kernel : 500 + 1000 * 2 = 2500 ∧ 1000 * (500 + 2) = 502000 := by
  exact ⟨rfl, rfl⟩

#print axioms frozensam_amort_dom
#print axioms frozensam_kernel
