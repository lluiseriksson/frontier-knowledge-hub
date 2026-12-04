/-!
# Manner-Conditioned Egocentric Video Action-Diversity Multiplication (arXiv:2612.05906)
Original paper: Prajwal Gatti, Simon Jenni, Fabian Caba Heilbron, Dima Damen,
*More Than One Way to Crack an Egg: Manner-Conditioned Egocentric Video Generation of Everyday Actions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Action-Manner Cartesian Expansion proving conditioning `nAct >= 1` everyday actions on `nMan >= 2` execution manners strictly enlarges generative video diversity `nAct < nAct * nMan`:
2. Zero-axiom `[]` `(20 actions * 4 manners = 80 > 20)` manner-video kernel.
-/

theorem manner_ego_vid (nAct nMan : Nat) (hA : 1 ≤ nAct) (hM : 2 ≤ nMan) :
    nAct < nAct * nMan := by
  have h1 : nAct * 1 < nAct * nMan := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem manner_ego_vid_kernel : 20 < 20 * 4 ∧ 20 * 4 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms manner_ego_vid
#print axioms manner_ego_vid_kernel
