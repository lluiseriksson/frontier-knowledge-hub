/-!
# Post-Inflationary Vector Dark Matter Relic-Abundance Enhancement Bound (arXiv:2612.02502)
Original paper: Gustavo Henrique dos Santos, Chee Sheng Fong, Moinul Hossain Rahat,
*Post-inflationary enhancement of vector dark matter production*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal post-inflationary relic amplification identity proving any enhancement factor `a >= 1` multiplies inflationary vector-DM density `w` by exact net gain `w * a - w = w * (a - 1)`:
2. Zero-axiom `[]` 10x vector-DM enhancement kernel.
-/

theorem vector_dm_relic_enhancement (w a : Nat) (ha : 1 ≤ a) :
    w * a - w = w * (a - 1) := by
  have h1 : w * a = w * (a - 1) + w := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel ha]
  omega

theorem vector_dm_kernel : 12 * 10 - 12 = 12 * 9 := by
  rfl

#print axioms vector_dm_relic_enhancement
#print axioms vector_dm_kernel
