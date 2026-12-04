/-!
# Recurring Reference-Bundle Hyperedge vs Pairwise Clique-Expansion Bound (arXiv:2612.05219)
Original paper: Pengjia Cui,
*What Aggregated Hyperlink Networks Hide: Recurring Reference Bundles in a 2013-2017 Reddit Archive*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bundle-vs-Clique Expansion Bound proving that for any recurring reference bundle of size `k >= 4`, its pairwise clique-projection edge count `e` (`2 * e = k * (k - 1)`) strictly exceeds bundle cardinality `k < e`:
2. Zero-axiom `[]` `(k = 6, e = 15)` Reddit reference-bundle kernel.
-/

theorem reddit_ref_bund (k e : Nat) (hK : 4 ≤ k) (hCli : 2 * e = k * (k - 1)) :
    k < e := by
  have h1 : 3 * k ≤ (k - 1) * k := Nat.mul_le_mul_right k (by omega)
  have h2 : (k - 1) * k = k * (k - 1) := Nat.mul_comm (k - 1) k
  omega

theorem reddit_ref_kernel : 2 * 15 = 6 * (6 - 1) ∧ 6 < 15 := by
  exact ⟨rfl, by decide⟩

#print axioms reddit_ref_bund
#print axioms reddit_ref_kernel
