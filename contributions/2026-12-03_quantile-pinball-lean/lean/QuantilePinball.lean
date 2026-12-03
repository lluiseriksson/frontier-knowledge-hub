/-!
# Attention to Quantiles (Regularized SGD): Pinball-Loss Non-Negativity & Zero-Iff (arXiv:2612.02713)
Original paper: Junyu Chen, Weining Wang, Ziyang Wei, and Wei Biao Wu,
*Attention to Quantiles: Statistical Theory for Regularized SGD*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator pinball quantile-loss theorem (`0 < t < D`, `pinball t D e := if 0 ≤ e then t * e else (t - D) * e`):
   proves `0 ≤ pinball t D e` ALWAYS AND exact zero-loss equivalence `pinball t D e = 0 ↔ e = 0`!
2. Zero-axiom `[]` `(t = 3, D = 4: e = 0 -> 0; e = 4 -> 12; e = -4 -> 4)` kernel.
-/

def pinball (t D e : Int) : Int := if 0 ≤ e then t * e else (t - D) * e

theorem quantile_pinball_loss_universal (t D e : Int)
    (ht0 : 0 < t) (htD : t < D) :
    0 ≤ pinball t D e ∧ (pinball t D e = 0 ↔ e = 0) := by
  unfold pinball
  split
  · rename_i he
    have hnn : 0 ≤ t * e := Int.mul_nonneg (by omega) he
    refine ⟨hnn, ⟨fun h0 => ?_, fun he0 => by rw [he0]; simp⟩⟩
    rcases Int.mul_eq_zero.mp h0 with h | h
    · omega
    · exact h
  · rename_i hne
    have hneg : 0 < -e := by omega
    have hdt : 0 < D - t := by omega
    have hp : 0 < (D - t) * (-e) := Int.mul_pos hdt hneg
    have hmul : (t - D) * e = (D - t) * (-e) := by
      rw [Int.sub_mul, Int.mul_neg, Int.sub_mul]
      omega
    refine ⟨by omega, ⟨fun h0 => by omega, fun he0 => by omega⟩⟩

theorem quantile_pinball_kernel :
    (pinball 3 4 0 = 0) ∧ (pinball 3 4 4 = 12) ∧ (pinball 3 4 (-4) = 4) :=
  ⟨rfl, rfl, rfl⟩

#print axioms quantile_pinball_loss_universal
#print axioms quantile_pinball_kernel
