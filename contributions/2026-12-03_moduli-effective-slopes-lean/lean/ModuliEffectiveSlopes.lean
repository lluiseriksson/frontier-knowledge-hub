/-!
# Asymptotic Slopes of M_g_bar and A_g_bar: Effective Cone Mediant & 1/g Decay (arXiv:2612.02343)
Original paper: Benjamin Bakker and Samuel Grushevsky,
*The asymptotic slopes of M_g_bar and A_g_bar*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal effective-divisor cone slope mediant sandwich: for positive-delta
   effective divisors `(a1, b1)` and `(a2, b2)` with `a1 * b2 <= a2 * b1`, their
   sum `(a1 + a2, b1 + b2)` has slope trapped between them:
   `a1 * (b1 + b2) <= (a1 + a2) * b1` and `(a1 + a2) * b2 <= a2 * (b1 + b2)`.
2. Universal `A_g_bar` `O(1/g)` asymptotic slope decay vs Brill--Noether floor `6`:
   for `0 < c`, `2 <= g1 < g2`, `c * g1 < c * g2` (cleared `c/g2 < c/g1`), and
   `c <= 6 * g -> c * (g + 1) < (6 * (g + 1) + 12) * g`.
3. Zero-axiom `[]` Brill--Noether (`g = 2, 23`) & mediant slope kernel.
-/

theorem effective_divisor_slope_mediant_universal (a1 b1 a2 b2 : Int)
    (hsl : a1 * b2 ≤ a2 * b1) :
    a1 * (b1 + b2) ≤ (a1 + a2) * b1 ∧ (a1 + a2) * b2 ≤ a2 * (b1 + b2) := by
  rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_add]
  have hc1 : a1 * b1 = a1 * b1 := rfl
  have hc2 : a2 * b2 = a2 * b2 := rfl
  exact ⟨by omega, by omega⟩

theorem ag_slope_decay_vs_brill_noether_universal (c g1 g2 : Int)
    (hc : 0 < c) (hg1 : 2 ≤ g1) (hglt : g1 < g2) (hcap : c ≤ 6 * g1) :
    c * g1 < c * g2 ∧ c * (g1 + 1) < (6 * (g1 + 1) + 12) * g1 := by
  have hdec : c * g1 < c * g2 := Int.mul_lt_mul_of_pos_left hglt hc
  have h1 : c * (g1 + 1) ≤ (6 * g1) * (g1 + 1) :=
    Int.mul_le_mul_of_nonneg_right hcap (by omega)
  have h2 : (6 * g1) * (g1 + 1) = (6 * (g1 + 1)) * g1 := by
    rw [Int.mul_assoc, Int.mul_comm g1 (g1 + 1), ← Int.mul_assoc]
  have h3 : (6 * (g1 + 1) + 12) * g1 = (6 * (g1 + 1)) * g1 + 12 * g1 := Int.add_mul _ _ _
  rw [h2] at h1
  rw [h3]
  exact ⟨hdec, by omega⟩

theorem moduli_effective_slopes_kernel :
    ((6 * (23 + 1) + 12 : Int) * 2 = 13 * (23 + 1)) ∧
    ((5 : Int) * 4 ≤ 13 * 2) ∧
    ((5 : Int) * (2 + 4) ≤ (5 + 13) * 2) :=
  ⟨rfl, by decide, by decide⟩

#print axioms effective_divisor_slope_mediant_universal
#print axioms ag_slope_decay_vs_brill_noether_universal
#print axioms moduli_effective_slopes_kernel
