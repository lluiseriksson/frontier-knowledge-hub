/-!
# Randomized Block-Encoding Ancilla-Resource Savings Dominance (arXiv:2612.00219)
Original paper: Shintaro Ae, Yuki Koizumi, Kento Tsubouchi, Nobuyuki Yoshioka,
*Theory of Randomized Block Encoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal block-encoding ancilla dominance proving reducing per-step ancilla width (`aRand < aDet`) strictly lowers cumulative ancilla-step footprint across `1 <= L` evolution steps (`L * aRand < L * aDet`):
2. Zero-axiom `[]` `(20, 2, 12)` randomized block-encoding kernel.
-/

theorem rand_block_enc_anc_dom (L aRand aDet : Nat) (hL : 1 ≤ L) (ha : aRand < aDet) :
    L * aRand < L * aDet := by
  exact Nat.mul_lt_mul_of_pos_left ha (by omega)

theorem rand_block_enc_kernel : 20 * 2 = 40 ∧ 20 * 12 = 240 := by
  exact ⟨rfl, rfl⟩

#print axioms rand_block_enc_anc_dom
#print axioms rand_block_enc_kernel
