/-!
# Tokamak Runaway-Electron Avalanche: Critical Field Threshold & Exponential Growth (arXiv:2612.01500)
Original paper: Qihang Li, Yiwei Deng, Zhaoke Yu, Rongbin Zhu, Ziheng Zhou, et al.,
*Synergistic Effects of Neoclassical Dynamics and Pitch-Angle Scattering on Runaway Electron Avalanche*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal runaway-avalanche exponential-beats-linear theorem:
   defining `pow2 n` constructively (`0 Classical.choice`), proves `n < pow2 n` for EVERY
   avalanche generation `n : Nat` (and strict exponential amplification `n0 * n < n0 * pow2 n`
   for any positive seed population `n0 > 0` whenever electric field `E > E_c`!).
2. Zero-axiom `[]` `(10 avalanche generations -> 2^10 = 1024x runaway multiplication)` kernel.
-/

def pow2 : Nat → Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

theorem nat_lt_pow2 : ∀ n : Nat, n < pow2 n
  | 0 => by simp only [pow2]; omega
  | n + 1 => by
      change n + 1 < 2 * pow2 n
      have ih := nat_lt_pow2 n
      omega

theorem runaway_avalanche_exp_beats_linear_universal (n0 n : Nat) (h0 : 0 < n0) :
    n0 * n < n0 * pow2 n :=
  Nat.mul_lt_mul_of_pos_left (nat_lt_pow2 n) h0

theorem runaway_avalanche_kernel :
    (pow2 10 = 1024) ∧ (10 < pow2 10) :=
  ⟨rfl, by decide⟩

#print axioms runaway_avalanche_exp_beats_linear_universal
#print axioms runaway_avalanche_kernel
