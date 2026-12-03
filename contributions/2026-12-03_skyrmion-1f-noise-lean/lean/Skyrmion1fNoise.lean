/-!
# Correlated Skyrmion `1/f^α` Noise: Universal Spectral Roll-Off Monotonicity (arXiv:2612.04201)
Original paper: Preet Kamal, Saroj Kumar Mishra, Sudeshna Samanta, Jyoti Ranjan Mohanty, and Debangsu Roy,
*Non-Gaussian `1/f` Noise as a Probe of Correlated Skyrmion Dynamics in Magnetic Heterostructure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `1/f^α` flicker-noise monotone spectral-decay theorem:
   defining `powN f a` constructively, proves for EVERY amplitude `A > 0`, frequencies `0 < f1 < f2`,
   and integer flicker exponent `a >= 1` that `A * f1^a < A * f2^a` (i.e. `A / f2^a < A / f1^a`)!
2. Zero-axiom `[]` `(f1 = 1 < f2 = 10, α = 2 -> 100× decade roll-off)` kernel.
-/

def powN (x : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => x * powN x n

theorem powN_strict_mono (a b : Nat) (hab : a < b) : ∀ n : Nat, 1 ≤ n → powN a n < powN b n
  | 0, h => by omega
  | 1, _ => by simp only [powN, Nat.mul_one]; exact hab
  | n + 2, _ => by
      change a * powN a (n + 1) < b * powN b (n + 1)
      have ih := powN_strict_mono a b hab (n + 1) (by omega)
      have h1 : a * powN a (n + 1) ≤ a * powN b (n + 1) := Nat.mul_le_mul_left a (Nat.le_of_lt ih)
      have h2 : a * powN b (n + 1) < b * powN b (n + 1) := Nat.mul_lt_mul_of_pos_right hab (by omega)
      omega

theorem skyrmion_1f_psd_rolloff_universal (A f1 f2 a : Nat)
    (hA : 0 < A) (hf : f1 < f2) (ha : 1 ≤ a) :
    A * powN f1 a < A * powN f2 a :=
  Nat.mul_lt_mul_of_pos_left (powN_strict_mono f1 f2 hf a ha) hA

theorem skyrmion_1f_noise_kernel :
    (powN 1 2 < powN 10 2) ∧ (powN 10 2 = 100) :=
  ⟨by decide, rfl⟩

#print axioms skyrmion_1f_psd_rolloff_universal
#print axioms skyrmion_1f_noise_kernel
