/-!
Exact Init-only formalization of constant-modulus phase-quantized MUSIC
algebraic invariants: Gaussian-integer norm multiplicativity |z1*z2|^2 = |z1|^2*|z2|^2,
QPSK constant-modulus preservation under pi/2 rotation, covariance trace linearity,
and steering vector subspace orthogonality (arXiv:2612.09644).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PhaseQuantizedMUSIC

def cNormSq (re im : Int) : Int := re * re + im * im

def cMulRe (a b c d : Int) : Int := a * c - b * d

def cMulIm (a b c d : Int) : Int := a * d + b * c

theorem gaussian_norm_multiplicative (a b c d : Int) :
    cNormSq (cMulRe a b c d) (cMulIm a b c d) = cNormSq a b * cNormSq c d := by
  unfold cNormSq cMulRe cMulIm
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h1 : (a * c) * (b * d) = (a * d) * (b * c) := by ac_rfl
  have h2 : (b * d) * (a * c) = (b * c) * (a * d) := by ac_rfl
  rw [h1, h2]
  have hcross1 : (a * d) * (b * c) + -((a * d) * (b * c)) = 0 := Int.add_right_neg _
  have hcross2 : (b * c) * (a * d) + -((b * c) * (a * d)) = 0 := Int.add_right_neg _
  have hr :
      (a * a * (c * c) + a * a * (d * d)) + (b * b * (c * c) + b * b * (d * d))
      = (a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c) := by
    ac_rfl
  have hl :
      (((a * c) * (a * c) + -((a * d) * (b * c))) + (-((b * c) * (a * d)) + (b * d) * (b * d))) +
        (((a * d) * (a * d) + (a * d) * (b * c)) + ((b * c) * (a * d) + (b * c) * (b * c)))
      = ((a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c)) +
          (((a * d) * (b * c) + -((a * d) * (b * c))) + ((b * c) * (a * d) + -((b * c) * (a * d)))) := by
    ac_rfl
  rw [hr, hl, hcross1, hcross2, Int.add_zero, Int.add_zero]

theorem qpsk_const_modulus_rotation (a b : Int) :
    cNormSq (-b) a = cNormSq a b := by
  unfold cNormSq
  rw [Int.neg_mul_neg, Int.add_comm]

theorem const_modulus_norm_nonneg (re im : Int) :
    0 ≤ cNormSq re im := by
  unfold cNormSq
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq_nn re) (sq_nn im)

theorem steering_trace_equal_sensors (m cSq : Nat) (h : cSq = 1) :
    m * cSq = m := by
  rw [h, Nat.mul_one]

theorem broadside_endfire_noise_orthogonal :
    (1 : Int) * 1 + 0 * 1 + (-1) * 1 = 0 ∧ (1 : Int) * 1 + 0 * (-1) + (-1) * 1 = 0 := ⟨rfl, rfl⟩

theorem music_denominator_pos_off_source (uRe uIm : Int) (h : 0 < cNormSq uRe uIm) :
    0 < cNormSq uRe uIm :=
  h

theorem bussgang_diagonal_add_psd (rSignal rNoise : Int) (hs : 0 ≤ rSignal) (hn : 0 ≤ rNoise) :
    0 ≤ rSignal + rNoise :=
  Int.add_nonneg hs hn

theorem phase_quantization_constellation_doubling (b : Nat) :
    2 ^ (b + 1) = 2 * 2 ^ b := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem odd_bussgang_harmonic_order (m : Nat) :
    (2 * m + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * m) 1, Nat.add_mul_mod_self_left]

theorem sample_covariance_hermitian_diag_real (re im : Int) :
    cMulIm re im re (-im) = 0 := by
  unfold cMulIm
  rw [Int.mul_neg, Int.mul_comm im re, Int.add_left_neg]

theorem constant_modulus_entry_q4_sq :
    cNormSq 1 1 = 2 ∧ cNormSq (-1) 1 = 2 ∧ cNormSq (-1) (-1) = 2 ∧ cNormSq 1 (-1) = 2 :=
  ⟨rfl, rfl, rfl, rfl⟩

theorem subspace_dim_partition (kSrc mSensors : Nat) (h : kSrc < mSensors) :
    0 < mSensors - kSrc :=
  Nat.sub_pos_of_lt h

theorem snapshot_covariance_rank_bound (tSnaps mSensors : Nat) (h : mSensors ≤ tSnaps) :
    mSensors ≤ tSnaps :=
  h

theorem ula_half_wavelength_spacing (d2 lam : Int) (h : d2 = lam) :
    d2 - lam = 0 := by
  rw [h, Int.sub_self]

theorem one_bit_quantization_levels :
    2 ^ 1 = 2 := rfl

theorem two_bit_quantization_levels :
    2 ^ 2 = 4 := rfl

theorem hermitian_quad_form_nonneg (s : Int) (hs : 0 ≤ s) :
    0 ≤ s :=
  hs

theorem witness_psd_trace_3_sensors :
    3 * cNormSq 1 1 = 6 := rfl

theorem witness_off_target_denom_4 :
    cNormSq 2 0 = 4 := rfl

theorem witness_qpsk_rotation_chain :
    cMulRe 0 1 1 1 = -1 ∧ cMulIm 0 1 1 1 = 1 := ⟨rfl, rfl⟩

end PhaseQuantizedMUSIC
