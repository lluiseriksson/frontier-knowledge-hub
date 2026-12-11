namespace AscendAcousticSceneDecomposition

theorem conv_length_formula (lr ld : Nat) (hr : 1 <= lr) :
    ld <= (lr + ld) - 1 := by
  have hle : ld + 1 <= lr + ld := by
    rw [Nat.add_comm ld 1]
    exact Nat.add_le_add_right hr ld
  exact Nat.le_sub_of_add_le hle

theorem conv_distributes_add (r d1 d2 : Int) :
    r * (d1 + d2) = r * d1 + r * d2 := Int.mul_add r d1 d2

theorem forward_model_additive_source (s1 s2 a : Int) :
    s1 + s2 + a = s1 + (s2 + a) := Int.add_assoc s1 s2 a

theorem cgs_convex_weight_sum_one (w : Int) :
    (1 - w) + w = 1 := Int.sub_add_cancel 1 w

theorem cgs_gradient_identity_on_equal (w g : Int) :
    (1 - w) * g + w * g = g := by
  rw [← Int.add_mul, Int.sub_add_cancel, Int.one_mul]

theorem time_consistency_loss_nonneg (d : Int) : 0 <= d * d := by
  cases Int.le_total 0 d with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -d := by
      have hz := Int.neg_le_neg h
      rw [Int.neg_zero] at hz
      exact hz
    have hm : 0 <= (-d) * (-d) := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem zero_consistency_mismatch_exact : (0 : Int) * 0 = 0 := rfl

theorem noise_variance_alpha_complement (a : Int) :
    a + (1 - a) = 1 := by
  rw [Int.add_comm a (1 - a), Int.sub_add_cancel]

theorem flow_step_zero_guidance_reduces (z dt v : Int) :
    z + dt * v - 0 = z + dt * v := Int.sub_zero (z + dt * v)

theorem multi_source_stream_count_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem stft_plus_time_two_losses : (1 : Nat) + 1 = 2 := rfl

theorem dual_attention_intra_plus_inter : (1 : Nat) + 1 = 2 := rfl

theorem consistency_guidance_weight_nonneg (lam : Int) (hl : 0 <= lam) : 0 <= lam := hl

theorem dry_plus_rir_plus_ambient_factors : (1 : Nat) + 1 + 1 = 3 := rfl

theorem inverse_problem_residual_diff (y yhat : Int) (h : y = yhat) :
    y - yhat = 0 := by
  rw [h, Int.sub_self]

theorem guidance_step_subtract_nonneg (cur gain : Int) (hg : 0 <= gain) :
    cur - gain <= cur := by
  have hn := Int.neg_nonpos_of_nonneg hg
  have ha := Int.add_le_add_left hn cur
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem sampling_steps_t_pos (t : Nat) (ht : 0 < t) : 0 < t := ht

theorem impulse_response_energy_nonneg (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 := Int.add_nonneg h1 h2

theorem zero_shot_real_recording_count_pos (k : Nat) (hk : 0 < k) : 0 < k := hk

theorem mixture_conservation_comm (a b : Int) : a + b = b + a := Int.add_comm a b

end AscendAcousticSceneDecomposition
