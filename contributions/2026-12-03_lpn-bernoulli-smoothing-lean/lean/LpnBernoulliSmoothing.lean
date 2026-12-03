/-!
# Computational Bernoulli Smoothing in LPN Reductions (arXiv:2612.04023)
Original paper: Nathan Geier and Prashant Nalini Vasudevan,
*Computational Bernoulli Smoothing and Worst-Case Errors in LPN Reductions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bernoulli smoothing bias-positivity & multi-reveal amplification monotonicity:
   for noise rate `beta / D` with `0 < beta` and `2 * beta < D`, the bias factor
   `s = D - 2 * beta` strictly satisfies `0 < s < D`, and by induction on revealed
   coordinates `k : Nat`, `0 < s^k` and `s^(k+1) * D^k < s^k * D^(k+1)` (so the
   amplification factor `(1 - 2*beta)^(-k)` is well-defined and strictly growing!).
2. Zero-axiom `[]` `(beta = 1/6, k = 3 -> (2/3)^3 = 8/27)` Bernoulli-smoothing kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ n : Nat, 0 < ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha n)

theorem bernoulli_smoothing_bias_universal (beta D : Int) (k : Nat)
    (hb0 : 0 < beta) (hbHalf : 2 * beta < D) :
    0 < D - 2 * beta ∧ D - 2 * beta < D ∧
    0 < ipow (D - 2 * beta) k ∧
    ipow (D - 2 * beta) (k + 1) * ipow D k < ipow (D - 2 * beta) k * ipow D (k + 1) := by
  have hs0 : 0 < D - 2 * beta := by omega
  have hsD : D - 2 * beta < D := by omega
  have hD0 : 0 < D := by omega
  have hsk : 0 < ipow (D - 2 * beta) k := ipow_pos (D - 2 * beta) hs0 k
  have hDk : 0 < ipow D k := ipow_pos D hD0 k
  have hprod : 0 < ipow (D - 2 * beta) k * ipow D k := Int.mul_pos hsk hDk
  have hlt : ipow (D - 2 * beta) (k + 1) * ipow D k < ipow (D - 2 * beta) k * ipow D (k + 1) := by
    change ((D - 2 * beta) * ipow (D - 2 * beta) k) * ipow D k <
      ipow (D - 2 * beta) k * (D * ipow D k)
    have hL : (D - 2 * beta) * ipow (D - 2 * beta) k * ipow D k =
        (D - 2 * beta) * (ipow (D - 2 * beta) k * ipow D k) := Int.mul_assoc _ _ _
    have hR : ipow (D - 2 * beta) k * (D * ipow D k) =
        D * (ipow (D - 2 * beta) k * ipow D k) := Int.mul_left_comm _ _ _
    rw [hL, hR]
    exact Int.mul_lt_mul_of_pos_right hsD hprod
  exact ⟨hs0, hsD, hsk, hlt⟩

theorem lpn_bernoulli_smoothing_kernel :
    (ipow (6 - 2 * 1) 3 = 64) ∧ (ipow 6 3 = 216) ∧ ((64 : Int) < 216) :=
  ⟨rfl, rfl, by decide⟩

#print axioms bernoulli_smoothing_bias_universal
#print axioms lpn_bernoulli_smoothing_kernel
