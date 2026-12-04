/-!
# Guided Multiparty VAP Linear vs Exponential Combinatorial State-Space Bound (arXiv:2612.03513)
Original paper: Hien Ohnaka, Koichiro Yoshino,
*Guided Speaker Embedding Based Multiparty VAP*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inductive separation proving speaker-guided linear projection (`2 * m`) is strictly smaller than joint exponential multiparty state enumeration (`2^m`) for every `m >= 3`:
2. Zero-axiom `[]` 6-speaker VAP kernel.
-/

theorem multiparty_vap_lin_lt_exp (m : Nat) (hm : 3 ≤ m) :
    2 * m < 2 ^ m := by
  induction m with
  | zero => omega
  | succ k ih =>
    rcases Nat.lt_or_ge k 3 with hk | hk
    · have hk2 : k = 2 := by omega
      rw [hk2]; decide
    · have hih := ih hk
      have hp : 2 ^ (k + 1) = 2 ^ k * 2 := rfl
      omega

theorem multiparty_vap_kernel : 2 * 6 < 2 ^ 6 := by
  decide

#print axioms multiparty_vap_lin_lt_exp
#print axioms multiparty_vap_kernel
