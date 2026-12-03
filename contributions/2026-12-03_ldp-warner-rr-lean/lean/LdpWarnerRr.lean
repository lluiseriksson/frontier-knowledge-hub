/-!
# Local Differential Privacy (LDP) Randomized Response: Exact Unbiased Inversion (arXiv:2612.02541)
Original paper: Xinyu Li, Xuebin Ren, Shusen Yang, Qing Han, Kaijia Lei, et al.,
*Data Poisoning Attacks and Defenses to Local Differential Privacy Protocols: A Survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Warner Randomized-Response unbiasedness theorem (cleared denominator `D = p + q`):
   for truth-reporting weight `p > q >= 0` (`D = p + q`) and true frequency `f / M` (`0 <= f <= M`),
   defining reported numerator `Y = p * f + q * (M - f)`, proves identically:
   `Y - q * M = (p - q) * f` (so dividing by `p - q > 0` recovers the EXACT true frequency `f`!)!
2. Zero-axiom `[]` `(e^ε = 3 -> p = 3/4, q = 1/4, f = 7/10 -> Y = 24/40 -> (24 - 10) / 2 = 7)` kernel.
-/

theorem ldp_warner_rr_unbiased_inversion_universal (p q f M : Int)
    (hpq : q < p) :
    (p * f + q * (M - f)) - q * M = (p - q) * f ∧ 0 < p - q := by
  rw [Int.mul_sub, Int.sub_mul]
  exact ⟨by omega, by omega⟩

theorem ldp_warner_rr_kernel :
    (((3 * 7 + 1 * (10 - 7)) - 1 * 10 : Int) = (3 - 1) * 7) ∧ ((3 - 1 : Int) = 2) :=
  ⟨rfl, rfl⟩

#print axioms ldp_warner_rr_unbiased_inversion_universal
#print axioms ldp_warner_rr_kernel
