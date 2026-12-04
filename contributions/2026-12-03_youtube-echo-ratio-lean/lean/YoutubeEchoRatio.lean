/-!
# Online News Discussion Reply-Echo Amplification Monotonicity (arXiv:2612.00860)
Original paper: Hyeonseung Kim, Jaehong Kim, Meeyoung Cha, Wonjae Lee,
*Praise Attracts, Blame Echoes: Suspected Foreign Influence in Korean News Discussions on YouTube*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal echo-share monotonicity proving additional coordinated replies (`r1 < r2`) strictly raise reply share `r / (c + r)` for any positive top-level comment base `c > 0`:
2. Zero-axiom `[]` comment-echo kernel.
-/

theorem youtube_echo_share_strict_mono (c r1 r2 : Nat) (hc : 0 < c) (hr : r1 < r2) :
    r1 * (c + r2) < r2 * (c + r1) := by
  have h1 : r1 * (c + r2) = r1 * c + r1 * r2 := Nat.mul_add r1 c r2
  have h2 : r2 * (c + r1) = r2 * c + r1 * r2 := by rw [Nat.mul_add, Nat.mul_comm r2 r1]
  have h3 : r1 * c < r2 * c := Nat.mul_lt_mul_of_pos_right hr hc
  omega

theorem youtube_echo_kernel : 140 * (100 + 260) < 260 * (100 + 140) := by
  decide

#print axioms youtube_echo_share_strict_mono
#print axioms youtube_echo_kernel
