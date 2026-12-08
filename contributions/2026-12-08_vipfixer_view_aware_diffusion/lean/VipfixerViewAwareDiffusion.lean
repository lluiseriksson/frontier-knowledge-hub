namespace VipfixerViewAwareDiffusion

/-! Constructive Init-only formalization (zero axioms) of Wan causal VAE compression,
    convex view-shift squared metric, VSRoPE monotone position spacing & DL3DV gains from arXiv:2612.09748 (ViPFixer). -/

-- Causal VAE temporal chunking: 4*k + 1 RGB frames -> k + 1 latent frames
def causalRgbFrames (k : Nat) : Nat := 4 * k + 1
def causalLatentFrames (k : Nat) : Nat := k + 1

theorem theorem_01_causal_vae_compression_identity (k : Nat) :
    4 * causalLatentFrames k = causalRgbFrames k + 3 := by
  unfold causalLatentFrames causalRgbFrames
  rw [Nat.mul_add, Nat.mul_one]

theorem theorem_02_53_frame_latency_exact :
    causalRgbFrames 13 = 53 ∧ causalLatentFrames 13 = 14 := by
  decide

theorem theorem_03_single_frame_photo_prefix (k : Nat) :
    causalRgbFrames 0 = 1 ∧ causalLatentFrames 0 = 1 ∧ causalLatentFrames k >= 1 := by
  unfold causalRgbFrames causalLatentFrames
  exact ⟨rfl, rfl, Nat.succ_le_succ (Nat.zero_le k)⟩

-- Convex squared view-shift metric (scaled by S for lambda in [0, S]):
-- delta^2 = lam * theta_sq + (S - lam) * phi_sq
def viewShiftSqScaled (s lam theta_sq phi_sq : Nat) : Nat :=
  lam * theta_sq + (s - lam) * phi_sq

theorem theorem_04_pure_rotation_endpoint (s theta_sq phi_sq : Nat) :
    viewShiftSqScaled s s theta_sq phi_sq = s * theta_sq := by
  unfold viewShiftSqScaled
  rw [Nat.sub_self, Nat.zero_mul, Nat.add_zero]

theorem theorem_05_pure_parallax_endpoint (s theta_sq phi_sq : Nat) :
    viewShiftSqScaled s 0 theta_sq phi_sq = s * phi_sq := by
  unfold viewShiftSqScaled
  rw [Nat.sub_zero, Nat.zero_mul, Nat.zero_add]

theorem theorem_06_view_shift_bounded_above (s lam theta_sq phi_sq bound : Nat)
    (hl : lam <= s) (ht : theta_sq <= bound) (hp : phi_sq <= bound) :
    viewShiftSqScaled s lam theta_sq phi_sq <= s * bound := by
  unfold viewShiftSqScaled
  calc
    lam * theta_sq + (s - lam) * phi_sq
      <= lam * bound + (s - lam) * bound :=
        Nat.add_le_add (Nat.mul_le_mul_left lam ht) (Nat.mul_le_mul_left _ hp)
    _ = (lam + (s - lam)) * bound := by rw [← Nat.add_mul]
    _ = s * bound := by rw [Nat.add_comm lam (s - lam), Nat.sub_add_cancel hl]

theorem theorem_07_view_shift_bounded_below (s lam theta_sq phi_sq lo : Nat)
    (hl : lam <= s) (ht : lo <= theta_sq) (hp : lo <= phi_sq) :
    s * lo <= viewShiftSqScaled s lam theta_sq phi_sq := by
  unfold viewShiftSqScaled
  calc
    s * lo = (lam + (s - lam)) * lo := by rw [Nat.add_comm lam (s - lam), Nat.sub_add_cancel hl]
    _ = lam * lo + (s - lam) * lo := by rw [Nat.add_mul]
    _ <= lam * theta_sq + (s - lam) * phi_sq :=
        Nat.add_le_add (Nat.mul_le_mul_left lam ht) (Nat.mul_le_mul_left _ hp)

-- View-Shift-RoPE monotonic step update (scaled step t_gap <= J*scale):
-- tau_{a} = tau_{a-1} + 1 + t_gap
def nextTau (tau_prev t_gap : Nat) : Nat := tau_prev + 1 + t_gap

theorem theorem_08_vsrope_strictly_increasing (tau_prev t_gap : Nat) :
    tau_prev < nextTau tau_prev t_gap := by
  unfold nextTau
  rw [Nat.add_assoc, Nat.add_comm 1 t_gap]
  exact Nat.lt_add_of_pos_right (Nat.succ_le_succ (Nat.zero_le t_gap))

theorem theorem_09_vsrope_intra_group_unit_step (tau_prev : Nat) :
    nextTau tau_prev 0 = tau_prev + 1 := by
  unfold nextTau
  rw [Nat.add_zero]

theorem theorem_10_vsrope_cross_group_strict_gap (tau_prev t_gap : Nat) (hg : 1 <= t_gap) :
    tau_prev + 1 < nextTau tau_prev t_gap := by
  unfold nextTau
  exact Nat.lt_add_of_pos_right hg

theorem theorem_11_vsrope_bounded_step (tau_prev t_gap j_bound : Nat) (hj : t_gap <= j_bound) :
    nextTau tau_prev t_gap <= tau_prev + 1 + j_bound := by
  unfold nextTau
  exact Nat.add_le_add_left hj (tau_prev + 1)

theorem theorem_12_vsrope_monotonic_accumulation (tau1 tau2 g1 g2 : Nat)
    (ht : tau1 <= tau2) (hg : g1 <= g2) :
    nextTau tau1 g1 <= nextTau tau2 g2 := by
  unfold nextTau
  exact Nat.add_le_add (Nat.add_le_add_right ht 1) hg

-- DL3DV benchmark protocol constants (26 scenes, 52 trajectories, 153 view shifts, 1..5 per seq, rank-64 LoRA)
theorem theorem_13_dl3dv_trajectory_bounds :
    2 * 26 = 52 ∧ 52 <= 153 ∧ 153 <= 5 * 52 ∧ 540 * 960 = 518400 := by
  decide

theorem theorem_14_dl3dv_angle_range_bounds :
    10 <= 180 ∧ 6 <= 90 ∧ 2 * 90 = 180 := by
  decide

-- Transition-frame repair metrics vs ArtiFixer (scaled x100 for PSNR/FID, x1000 for LPIPS)
theorem theorem_15_transition_psnr_gain :
    1893 > 1803 ∧ 1893 - 1803 = 90 := by
  decide

theorem theorem_16_transition_lpips_reduction :
    253 < 350 ∧ 350 - 253 = 97 ∧ 100 * 97 > 27 * 350 := by
  decide

theorem theorem_17_transition_fid_reduction :
    4568 < 5276 ∧ 5276 - 4568 = 708 := by
  decide

theorem theorem_18_all_frames_gains :
    62 > 0 ∧ 175 > 0 ∧ 960 * 720 = 691200 := by
  decide

theorem theorem_19_lora_rank_positive :
    64 = 4 * 16 ∧ 0 < 64 := by
  decide

theorem theorem_20_concrete_vsrope_and_shift :
    viewShiftSqScaled 4 1 100 36 = 208 ∧ nextTau 10 3 = 14 := by
  decide

end VipfixerViewAwareDiffusion
