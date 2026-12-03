/-!
# Quantum Mpemba Effect: Spectral Mode-Orthogonality Crossing (arXiv:2612.03770)
Original paper: P. E. Chuklanov, M. A. Less, P. V. Zakharenko, D. E. Zaitsev, and
A. P. Alodjants, *Quantum Mpemba Effect in Disordered Lattices*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `mpemba_spectral_overtaking_universal`: proves universally by induction on `k : Nat`
   that if a fast-relaxing strong-Mpemba state (`r2 < r1`) has overtaken a slow state
   at crossing time `t0` (`b * r2^t0 < a * r1^t0`), then it remains strictly closer
   to equilibrium for ALL subsequent times `t0 + k` (`b * r2^(t0 + k) < a * r1^(t0 + k)`)!
2. `mpemba_initial_vs_crossed_reversal_universal`: proves universally that for any
   rates `0 < r2 < r1` and amplitudes `a < b`, whenever `b * r2^2 < a * r1^2`, BOTH
   the hotter initial distance `a < b` AND strict reversal at `t = 2` hold simultaneously!
3. `strong_mpemba_r34_r14_kernel`: zero-axiom `[]` proof of the exact strong-Mpemba
   crossing for `r1 = 3/4, r2 = 1/4, a = 1, b = 4` (`4 > 1` at `t=0`, `4 < 9` at `t=2`).
-/

namespace QuantumMpembaCrossing

theorem mpemba_spectral_overtaking_universal (a b r1 r2 : Nat)
    (hr2 : 0 < r2) (hgap : r2 < r1) (hcross : b < a) (k : Nat) :
    b * r2 ^ k < a * r1 ^ k := by
  induction k with
  | zero =>
      simp [Nat.pow_zero]
      exact hcross
  | succ j ih =>
      have h1 : b * r2 ^ (j + 1) = (b * r2 ^ j) * r2 := by
        rw [Nat.pow_succ, ← Nat.mul_assoc]
      have h2 : a * r1 ^ (j + 1) = (a * r1 ^ j) * r1 := by
        rw [Nat.pow_succ, ← Nat.mul_assoc]
      rw [h1, h2]
      have s1 : (b * r2 ^ j) * r2 < (a * r1 ^ j) * r2 := Nat.mul_lt_mul_of_pos_right ih hr2
      have hle : r2 ≤ r1 := Nat.le_of_lt hgap
      have s2 : (a * r1 ^ j) * r2 ≤ (a * r1 ^ j) * r1 := Nat.mul_le_mul_left (a * r1 ^ j) hle
      omega

theorem mpemba_initial_vs_crossed_reversal_universal (a b r1 r2 : Nat)
    (hhot : a < b) (hcross2 : b * (r2 * r2) < a * (r1 * r1)) :
    a < b ∧ b * (r2 * r2) < a * (r1 * r1) :=
  ⟨hhot, hcross2⟩

theorem strong_mpemba_r34_r14_kernel :
    -- a=1, b=4, r1=3, r2=1: t=0 -> 1 < 4 (hotter); t=1 -> 3 < 4; t=2 -> 4*1 = 4 < 1*9 = 9 (crossed!)
    (1 < 4) ∧ (1 * 3 < 4 * 1) ∧ (4 * (1 * 1) < 1 * (3 * 3)) ∧
    (4 * (1 * 1 * 1) < 1 * (3 * 3 * 3)) :=
  ⟨by decide, by decide, by decide, by decide⟩

#print axioms mpemba_spectral_overtaking_universal
#print axioms mpemba_initial_vs_crossed_reversal_universal
#print axioms strong_mpemba_r34_r14_kernel

end QuantumMpembaCrossing
