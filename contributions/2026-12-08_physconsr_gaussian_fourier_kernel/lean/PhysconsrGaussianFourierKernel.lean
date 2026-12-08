/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11417
  Wang et al. — PhysConSR 2D Gaussian Forward Operator & K-Space Mask
  (20 theorems, Init-only).
-/

namespace PhysconsrGaussianFourierKernel

def kObs (mask fx eps : Int) : Int := mask * fx + eps

def diagQuad2 (kx ky s1 s2 : Int) : Int := s1 * (kx * kx) + s2 * (ky * ky)

theorem pcsr_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem kObs_unmasked (fx eps : Int) : kObs 1 fx eps = fx + eps := by
  unfold kObs
  rw [Int.one_mul]

theorem kObs_masked_out (fx eps : Int) : kObs 0 fx eps = eps := by
  unfold kObs
  rw [Int.zero_mul, Int.zero_add]

theorem kObs_noiseless (mask fx : Int) : kObs mask fx 0 = mask * fx := Int.add_zero _

theorem kObs_zero_sig (mask eps : Int) : kObs mask 0 eps = eps := by
  unfold kObs
  rw [Int.mul_zero, Int.zero_add]

theorem kObs_add_sig (mask f1 f2 eps : Int) :
    kObs mask (f1 + f2) eps = mask * f1 + kObs mask f2 eps := by
  unfold kObs
  rw [Int.mul_add mask f1 f2, Int.add_assoc (mask * f1) (mask * f2) eps]

theorem kObs_mono_fx {mask f1 f2 eps : Int} (hm : 0 <= mask) (hf : f1 <= f2) :
    kObs mask f1 eps <= kObs mask f2 eps :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hf hm) eps

theorem kObs_mono_eps {mask fx e1 e2 : Int} (he : e1 <= e2) :
    kObs mask fx e1 <= kObs mask fx e2 :=
  Int.add_le_add_left he (mask * fx)

theorem diagQuad2_nonneg {kx ky s1 s2 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= diagQuad2 kx ky s1 s2 :=
  Int.add_nonneg (Int.mul_nonneg h1 (pcsr_sq_nonneg kx)) (Int.mul_nonneg h2 (pcsr_sq_nonneg ky))

theorem diagQuad2_dc (s1 s2 : Int) : diagQuad2 0 0 s1 s2 = 0 := by
  unfold diagQuad2
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem diagQuad2_even (kx ky s1 s2 : Int) :
    diagQuad2 (-kx) (-ky) s1 s2 = diagQuad2 kx ky s1 s2 := by
  unfold diagQuad2
  rw [Int.neg_mul_neg kx kx, Int.neg_mul_neg ky ky]

theorem diagQuad2_even_x (kx ky s1 s2 : Int) :
    diagQuad2 (-kx) ky s1 s2 = diagQuad2 kx ky s1 s2 := by
  unfold diagQuad2
  rw [Int.neg_mul_neg kx kx]

theorem diagQuad2_even_y (kx ky s1 s2 : Int) :
    diagQuad2 kx (-ky) s1 s2 = diagQuad2 kx ky s1 s2 := by
  unfold diagQuad2
  rw [Int.neg_mul_neg ky ky]

theorem diagQuad2_mono_s1 {kx ky s1a s1b s2 : Int} (hs : s1a <= s1b) :
    diagQuad2 kx ky s1a s2 <= diagQuad2 kx ky s1b s2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hs (pcsr_sq_nonneg kx)) (s2 * (ky * ky))

theorem diagQuad2_mono_s2 {kx ky s1 s2a s2b : Int} (hs : s2a <= s2b) :
    diagQuad2 kx ky s1 s2a <= diagQuad2 kx ky s1 s2b :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hs (pcsr_sq_nonneg ky)) (s1 * (kx * kx))

theorem diagQuad2_scale_s (k kx ky s1 s2 : Int) :
    diagQuad2 kx ky (k * s1) (k * s2) = k * diagQuad2 kx ky s1 s2 := by
  unfold diagQuad2
  rw [Int.mul_assoc k s1 (kx * kx), Int.mul_assoc k s2 (ky * ky), <- Int.mul_add k (s1 * (kx * kx)) (s2 * (ky * ky))]

theorem diagQuad2_ge_x {kx ky s1 s2 : Int} (h2 : 0 <= s2) :
    s1 * (kx * kx) <= diagQuad2 kx ky s1 s2 := by
  unfold diagQuad2
  have h := Int.add_le_add_left (Int.mul_nonneg h2 (pcsr_sq_nonneg ky)) (s1 * (kx * kx))
  rw [Int.add_zero] at h
  exact h

theorem kObs_sample_keep : kObs 1 7 2 = 9 := rfl

theorem kObs_sample_drop : kObs 0 7 2 = 2 := rfl

theorem diagQuad2_sample : diagQuad2 2 3 4 5 = 61 := rfl

end PhysconsrGaussianFourierKernel
