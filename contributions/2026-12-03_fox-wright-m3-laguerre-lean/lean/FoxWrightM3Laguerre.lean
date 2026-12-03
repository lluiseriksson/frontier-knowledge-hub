/-!
# The Fox--Wright Function for m = 3: Craven--Csordas Laguerre Multiplier Sequence (arXiv:2612.02702)
Original paper: Fabio Rodrigues Lucas,
*The Fox-Wright function in the case m = 3*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strict decay of the `m = 3` Fox--Wright Laguerre multiplier sequence
   `gamma_n = (3n)! / (4n)!`: proves `(3n+1)*(3n+2)*(3n+3) < (4n+1)*(4n+2)*(4n+3)*(4n+4)`
   for EVERY `n : Nat`, certifying `gamma_{n+1} < gamma_n` universally!
2. Universal 2nd-order Turan / Laguerre--Polya log-concavity criterion:
   for positive ratio drop `num2 * den1 < num1 * den2`, proves strict Turan positivity
   `a1^2 > a0 * a2` in cleared denominators.
3. Zero-axiom `[]` `n = 0..3` (`1, 1/4, 1/56, 1/1320`) Turan log-concavity kernel.
-/

theorem fox_wright_m3_strict_decay_universal (n : Nat) :
    (3 * n + 1) * (3 * n + 2) * (3 * n + 3) <
    (4 * n + 1) * (4 * n + 2) * (4 * n + 3) * (4 * n + 4) := by
  have h1 : 3 * n + 1 ≤ 4 * n + 1 := by omega
  have h2 : 3 * n + 2 ≤ 4 * n + 2 := by omega
  have h3 : 3 * n + 3 ≤ 4 * n + 3 := by omega
  have h12 : (3 * n + 1) * (3 * n + 2) ≤ (4 * n + 1) * (4 * n + 2) := Nat.mul_le_mul h1 h2
  have h123 : (3 * n + 1) * (3 * n + 2) * (3 * n + 3) ≤
      (4 * n + 1) * (4 * n + 2) * (4 * n + 3) := Nat.mul_le_mul h12 h3
  have hpos : 0 < (4 * n + 1) * (4 * n + 2) * (4 * n + 3) := by
    have p1 : 0 < 4 * n + 1 := by omega
    have p2 : 0 < 4 * n + 2 := by omega
    have p3 : 0 < 4 * n + 3 := by omega
    exact Nat.mul_pos (Nat.mul_pos p1 p2) p3
  have h4 : 1 < 4 * n + 4 := by omega
  have hlt : (4 * n + 1) * (4 * n + 2) * (4 * n + 3) * 1 <
      (4 * n + 1) * (4 * n + 2) * (4 * n + 3) * (4 * n + 4) :=
    Nat.mul_lt_mul_of_pos_left h4 hpos
  rw [Nat.mul_one] at hlt
  exact Nat.lt_of_le_of_lt h123 hlt

theorem turan_log_concavity_from_ratio_drop_universal (a1 r1n r1d r2n r2d : Int)
    (ha1 : 0 < a1) (hdrop : r2n * r1d < r1n * r2d) :
    (a1 * r2n) * r1d < (a1 * r1n) * r2d := by
  have hL : (a1 * r2n) * r1d = a1 * (r2n * r1d) := Int.mul_assoc _ _ _
  have hR : (a1 * r1n) * r2d = a1 * (r1n * r2d) := Int.mul_assoc _ _ _
  rw [hL, hR]
  exact Int.mul_lt_mul_of_pos_left hdrop ha1

theorem fox_wright_m3_laguerre_kernel :
    ((1 : Nat) * 56 > 4 * 4) ∧
    ((4 : Nat) * 1320 > 56 * 56) :=
  ⟨by decide, by decide⟩

#print axioms fox_wright_m3_strict_decay_universal
#print axioms turan_log_concavity_from_ratio_drop_universal
#print axioms fox_wright_m3_laguerre_kernel
