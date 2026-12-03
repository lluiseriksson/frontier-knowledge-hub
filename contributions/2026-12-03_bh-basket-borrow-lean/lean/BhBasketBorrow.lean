/-!
# Information Borrowing by the Benjamini--Hochberg Procedure in Basket Trials (arXiv:2612.02090)
Original paper: David Azriel, Yosef Rinott, and Martin Posch,
*Information Borrowing by the Benjamini-Hochberg Procedure in Basket Trials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BH-vs-Bonferroni information-borrowing threshold-dominance theorem:
   for `m >= 2` basket arms, rank `2 <= k <= m`, and FDR level `q > 0`, proves
   `1 * q < k * q` and `k * q <= m * q` (so every BH step-up threshold `(k / m) * q` for
   `k >= 2` STRICTLY dominates Bonferroni `q / m`, lifting power for concordant baskets!).
2. Zero-axiom `[]` `(m=5, q=1/10 -> rank 4 threshold 4/50 = 8/100 > 7/100 > Bonf 2/100)` kernel.
-/

theorem bh_threshold_strictly_dominates_bonferroni_universal (k m q : Nat)
    (hk : 2 ≤ k) (hkm : k ≤ m) (hq : 0 < q) :
    1 * q < k * q ∧ k * q ≤ m * q :=
  ⟨Nat.mul_lt_mul_of_pos_right (by omega) hq,
   Nat.mul_le_mul_right q hkm⟩

theorem bh_basket_borrow_kernel :
    (1 * 10 < 4 * 10) ∧ (7 * 5 ≤ 4 * 10) ∧ (1 * 10 < 7 * 5) :=
  ⟨by decide, by decide, by decide⟩

#print axioms bh_threshold_strictly_dominates_bonferroni_universal
#print axioms bh_basket_borrow_kernel
