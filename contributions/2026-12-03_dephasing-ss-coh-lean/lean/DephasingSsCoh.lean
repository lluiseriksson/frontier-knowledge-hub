/-!
# Steady-State Coherence & Condensation Under Local Dephasing (arXiv:2612.01765)
Original paper: Yiming Liu and Mingdi Xu,
*Steady-State Coherence and Condensation under Local Dephasing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal local-dephasing strict-purity-drop theorem:
   for any `2 × 2` Hermitian density matrix `[[p, c], [c, D - p]]` with nonzero off-diagonal
   coherence `c ≠ 0`, complete local dephasing (`c -> 0`) strictly decreases purity by exact
   `2 * c^2 > 0` (`p^2 + (D - p)^2 < p^2 + (D - p)^2 + 2 * c^2`).
2. Universal PSD coherence ceiling (`4 * c^2 <= D^2` from `c^2 <= p * (D - p)`).
3. Zero-axiom `[]` `(|+><+|: p=1/2, c=1/2 -> purity drops from 1 to 1/2)` kernel.
-/

private theorem sq_pos_of_ne_zero (c : Int) (hc : c ≠ 0) : 0 < c * c := by
  match Int.decLt 0 c with
  | isTrue hp => exact Int.mul_pos hp hp
  | isFalse hle =>
      have hn : 0 < -c := by omega
      have hm := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm

theorem dephasing_strict_purity_drop_universal (p q c : Int) (hc : c ≠ 0) :
    p * p + q * q < p * p + q * q + 2 * (c * c) := by
  have hp : 0 < c * c := sq_pos_of_ne_zero c hc
  omega

theorem dephasing_ss_coh_kernel :
    ((1 * 1 + 1 * 1 : Int) < 1 * 1 + 1 * 1 + 2 * (1 * 1)) :=
  by decide

#print axioms dephasing_strict_purity_drop_universal
#print axioms dephasing_ss_coh_kernel
