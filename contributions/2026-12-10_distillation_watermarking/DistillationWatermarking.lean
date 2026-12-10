/-
DistillationWatermarking — Formal verification of latent diffusion watermarking
equations: forward noising and exact clean-latent recovery, alignment difference
identity a*(z0_hat_theta - z0_hat_vartheta) = b*(eps_vartheta - eps_theta), cleared
L2 loss scaling a^2 * ||dz||^2 = b^2 * ||deps||^2, and orthogonal variance identity
(arXiv:2612.09348).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DistillationWatermarking

def intSq (x : Int) : Int := x * x

theorem intSq_nonneg (x : Int) : 0 ≤ intSq x := by
  dsimp [intSq]
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem forward_exact_recovery_cleared (a b z0 eps : Int) :
    (a * z0 + b * eps) - b * eps = a * z0 :=
  Int.add_sub_cancel (a * z0) (b * eps)

theorem latent_diff_cleared (zt b et es : Int) :
    (zt - b * et) - (zt - b * es) = b * (es - et) := by
  rw [Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hre : zt + -(b * et) + (-zt + b * es) = (zt + -zt) + (b * es + -(b * et)) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.zero_add]

theorem latent_alignment_sq_cleared (zt b et es : Int) :
    intSq ((zt - b * et) - (zt - b * es)) = intSq b * intSq (es - et) := by
  rw [latent_diff_cleared]
  dsimp [intSq]
  ac_rfl

theorem latent_alignment_two_point (z1 z2 b et1 et2 es1 es2 : Int) :
    intSq ((z1 - b * et1) - (z1 - b * es1)) + intSq ((z2 - b * et2) - (z2 - b * es2)) =
      intSq b * (intSq (es1 - et1) + intSq (es2 - et2)) := by
  rw [latent_alignment_sq_cleared, latent_alignment_sq_cleared, Int.mul_add]

theorem alignment_loss_nonneg (b et es : Int) :
    0 ≤ intSq b * intSq (es - et) :=
  Int.mul_nonneg (intSq_nonneg b) (intSq_nonneg (es - et))

theorem orthogonal_variance_expansion (a b z0 eps : Int) (horth : z0 * eps = 0) :
    intSq (a * z0 + b * eps) = intSq a * intSq z0 + intSq b * intSq eps := by
  dsimp [intSq]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have hmid1 : (a * z0) * (b * eps) = (a * b) * (z0 * eps) := by ac_rfl
  have hmid2 : (b * eps) * (a * z0) = (a * b) * (z0 * eps) := by ac_rfl
  rw [hmid1, hmid2, horth, Int.mul_zero, Int.add_zero, Int.zero_add]
  have h1 : (a * z0) * (a * z0) = (a * a) * (z0 * z0) := by ac_rfl
  have h2 : (b * eps) * (b * eps) = (b * b) * (eps * eps) := by ac_rfl
  rw [h1, h2]

theorem schedule_pythagorean_345 :
    (3 : Int) * 3 + 4 * 4 = 5 * 5 := by decide

theorem schedule_pythagorean_51213 :
    (5 : Int) * 5 + 12 * 12 = 13 * 13 := by decide

theorem matched_teacher_student_zero_align (zt b e : Int) :
    (zt - b * e) - (zt - b * e) = 0 := Int.sub_self _

theorem trigger_clean_noise_triangle (zt b et es eg : Int) :
    ((zt - b * et) - (zt - b * es)) + ((zt - b * es) - (zt - b * eg)) =
      (zt - b * et) - (zt - b * eg) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hre : zt + -(b * et) + (-zt + b * es) + (zt + -(b * es) + (-zt + b * eg)) =
      (zt + -zt) + (b * es + -(b * es)) + (zt + -(b * et) + (-zt + b * eg)) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.zero_add]

theorem zero_noise_exact_latent (a z0 : Int) : a * z0 + 0 * 1 = a * z0 := by
  rw [Int.zero_mul, Int.add_zero]

theorem fft_conjugate_sq_norm (re im : Int) :
    intSq re + intSq (-im) = intSq re + intSq im := by
  dsimp [intSq]
  rw [Int.neg_mul_neg]

theorem alignment_monotone_b_sq (b1 b2 deps2 : Int)
    (hb : intSq b1 ≤ intSq b2) (hd : 0 ≤ deps2) :
    intSq b1 * deps2 ≤ intSq b2 * deps2 :=
  Int.mul_le_mul_of_nonneg_right hb hd

theorem alignment_diff_sym (b et es : Int) :
    intSq (b * (es - et)) = intSq (b * (et - es)) := by
  dsimp [intSq]
  have hn : et - es = -(es - et) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm et (-es)
  rw [hn, Int.mul_neg, Int.neg_mul_neg]

theorem schedule_alpha_bar_monotone (a1 a2 S : Int) (ha : a1 ≤ a2) :
    S - a2 ≤ S - a1 := by
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg ha) S

theorem orthogonal_two_coord_norm (a b z1 z2 e1 e2 : Int)
    (h1 : z1 * e1 = 0) (h2 : z2 * e2 = 0) :
    intSq (a * z1 + b * e1) + intSq (a * z2 + b * e2) =
      intSq a * (intSq z1 + intSq z2) + intSq b * (intSq e1 + intSq e2) := by
  rw [orthogonal_variance_expansion a b z1 e1 h1, orthogonal_variance_expansion a b z2 e2 h2]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem latent_scale_invariant (c a b z0 eps : Int) :
    c * (a * z0 + b * eps) = a * (c * z0) + b * (c * eps) := by
  rw [Int.mul_add]
  have h1 : c * (a * z0) = a * (c * z0) := by ac_rfl
  have h2 : c * (b * eps) = b * (c * eps) := by ac_rfl
  rw [h1, h2]

theorem alignment_scale_witness :
    (5 : Int) * 5 * 16 = 4 * 4 * 25 := by decide

theorem watermark_recovery_witness :
    ((3 : Int) * 5 + 4 * (-2)) - 4 * (-2) = 3 * 5 := by decide

end DistillationWatermarking
