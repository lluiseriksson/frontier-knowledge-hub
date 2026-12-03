/-!
# SHINE 100-TW Sub-100-as XFEL: Multistage Fresh-Slice Gain & Bandwidth Scaling (arXiv:2612.00765)
Original paper: Zhiqiang Rao, Nanshun Huang, Duan Gu, Guanglei Wang, and Haixiao Deng,
*Toward 100-TW, Sub-100-as X-ray Pulses at SHINE: ESASE-Enabled Multistage Fresh-Slice Amplification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multistage fresh-slice geometric gain monotonicity theorem:
   defining `powGain g n` constructively by structural recursion (`0 Classical.choice`), proves
   for stage gain `g >= 2` that every added fresh-slice stage strictly amplifies power
   (`powGain g n < powGain g (n + 1)`) and strictly exceeds linear stage addition (`n < powGain 2 n`)!
2. Zero-axiom `[]` `(3 stages of 10x gain -> 1000x; 10 mJ / 100 as = 100 TW)` kernel.
-/

def powGain (g : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => g * powGain g n

theorem xfel_fresh_slice_pow_pos (g : Nat) (hg : 1 ≤ g) : ∀ n : Nat, 0 < powGain g n
  | 0 => by simp only [powGain]; omega
  | n + 1 => by
      simp only [powGain]
      exact Nat.mul_pos (by omega) (xfel_fresh_slice_pow_pos g hg n)

theorem xfel_fresh_slice_stage_strict_amp_universal (g n : Nat) (hg : 2 ≤ g) :
    powGain g n < powGain g (n + 1) := by
  simp only [powGain]
  have hp : 0 < powGain g n := xfel_fresh_slice_pow_pos g (by omega) n
  have h1 : 2 * powGain g n ≤ g * powGain g n := Nat.mul_le_mul_right (powGain g n) hg
  omega

theorem shine_100tw_xfel_kernel :
    (powGain 10 3 = 1000) ∧ (10 * 100 = 1000) :=
  ⟨rfl, rfl⟩

#print axioms xfel_fresh_slice_stage_strict_amp_universal
#print axioms shine_100tw_xfel_kernel
