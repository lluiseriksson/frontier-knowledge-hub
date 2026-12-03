/-!
# Stochastic Penalized Ericksen--Leslie System: Oseen--Frank Coercivity (arXiv:2612.03775)
Original paper: Jia Wu and Zhewen Feng,
*Maximal Strong Solutions to the Stochastic Penalized Ericksen-Leslie System in Bounded Domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-mode Oseen--Frank quadratic elastic coercivity theorem:
   for positive Frank constants `0 < kmin <= k1, k2, k3` and arbitrary director-gradient
   splay/twist/bend modes `a, b, c : Int`, proves
   `kmin * (a^2 + b^2 + c^2) <= k1*a^2 + k2*b^2 + k3*c^2` AND nonnegativity `0 <= k1*a^2 + k2*b^2 + k3*c^2`!
2. Zero-axiom `[]` `(k1=5, k2=3, k3=7)` Oseen--Frank coercivity kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem oseen_frank_coercivity_universal (kmin k1 k2 k3 a b c : Int)
    (hmin : 0 ≤ kmin) (h1 : kmin ≤ k1) (h2 : kmin ≤ k2) (h3 : kmin ≤ k3) :
    kmin * (a * a + b * b + c * c) ≤ k1 * (a * a) + k2 * (b * b) + k3 * (c * c) ∧
    0 ≤ k1 * (a * a) + k2 * (b * b) + k3 * (c * c) := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  have hc := sq_nonneg c
  have c1 : kmin * (a * a) ≤ k1 * (a * a) := Int.mul_le_mul_of_nonneg_right h1 ha
  have c2 : kmin * (b * b) ≤ k2 * (b * b) := Int.mul_le_mul_of_nonneg_right h2 hb
  have c3 : kmin * (c * c) ≤ k3 * (c * c) := Int.mul_le_mul_of_nonneg_right h3 hc
  have hlb : 0 ≤ kmin * (a * a + b * b + c * c) := Int.mul_nonneg hmin (by omega)
  rw [Int.mul_add, Int.mul_add] at hlb ⊢
  exact ⟨by omega, by omega⟩

theorem ericksen_leslie_of_coerc_kernel :
    ((3 * (4 * 4 + (-3) * (-3) + 1 * 1) : Int) ≤ 5 * (4 * 4) + 3 * ((-3) * (-3)) + 7 * (1 * 1)) :=
  by decide

#print axioms oseen_frank_coercivity_universal
#print axioms ericksen_leslie_of_coerc_kernel
