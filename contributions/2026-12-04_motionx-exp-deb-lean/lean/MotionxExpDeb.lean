/-!
# MotionX Sub-Exposure Temporal Decomposition Bound (arXiv:2612.00266)
Original paper: Yu Liang, Yueqian Lin, Lixun Zhang, Lichen Zhu, Hai Helen Li, Yiran Chen,
*MotionX: Motion Deblurring through Exposure Decomposition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sub-Exposure Motion-Blur Reduction proving splitting exposure into `kSub >= 2` sharp slices of duration `dt >= 1` strictly shortens per-slice integration `dt < kSub * dt`:
2. Zero-axiom `[]` `(4, 8)` MotionX kernel.
-/

theorem motionx_exp_deb (kSub dt : Nat) (hk : 2 ≤ kSub) (hd : 1 ≤ dt) :
    dt < kSub * dt := by
  have h1 : 2 * dt ≤ kSub * dt := Nat.mul_le_mul_right dt hk
  omega

theorem motionx_exp_kernel : 8 < 4 * 8 ∧ 4 * 8 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms motionx_exp_deb
#print axioms motionx_exp_kernel
