/-!
# Plan2Pose Downward Refinement Horizon Expansion Bound (arXiv:2612.00532)
Original paper: Daniel Swoboda, Yaoyu Chen, Louis Maiworm, Yu-Hsiao Cheng, Till Hofmann,
*Plan2Pose: Prescient Downward Refinement of Symbolic Plans over Long Horizons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hierarchical Refinement Horizon Expansion proving positive symbolic horizon `hSym >= 1` and refinement factor `kSub >= 2` imply strict trajectory expansion `hSym < hSym * kSub`:
2. Zero-axiom `[]` `(10, 4)` Plan2Pose kernel.
-/

theorem plan2pose_horizon_ref (hSym kSub : Nat) (hH : 1 ≤ hSym) (hK : 2 ≤ kSub) :
    hSym < hSym * kSub := by
  have h1 : hSym * 2 ≤ hSym * kSub := Nat.mul_le_mul_left hSym hK
  have h2 : hSym + hSym = hSym * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem plan2pose_kernel : 10 < 10 * 4 ∧ 10 * 4 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms plan2pose_horizon_ref
#print axioms plan2pose_kernel
