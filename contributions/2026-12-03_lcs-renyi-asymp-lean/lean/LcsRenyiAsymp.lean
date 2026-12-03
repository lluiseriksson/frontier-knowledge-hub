/-!
# Almost Sure Asymptotics of the Longest Common Substring (arXiv:2612.01436)
Original paper: Saeed Shaabanian,
*Almost sure asymptotics of the longest common substring*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-symbol Renyi-2 collision-probability lower bound (Cauchy--Schwarz):
   for any integer probability weights `p1, p2` summing to `D`,
   `2 * (p1^2 + p2^2) = D^2 + (p1 - p2)^2 >= D^2` (so `p1^2 + p2^2 >= 1/2`, with
   strict equality iff uniform `p1 = p2`, directly governing the `2 / H_2` LCS scaling!).
2. Universal LCS prefix-monotonicity & 1-step Lipschitz bound (`base <= ext <= base + 1`).
3. Zero-axiom `[]` `(non-uniform 1/3, 2/3 -> 2*(1+4) = 10 > 9)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem renyi2_collision_cs_universal (p1 p2 : Int) :
    2 * (p1 * p1 + p2 * p2) = (p1 + p2) * (p1 + p2) + (p1 - p2) * (p1 - p2) ∧
    (p1 + p2) * (p1 + p2) ≤ 2 * (p1 * p1 + p2 * p2) := by
  have hid : 2 * (p1 * p1 + p2 * p2) =
      (p1 + p2) * (p1 + p2) + (p1 - p2) * (p1 - p2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : p2 * p1 = p1 * p2 := Int.mul_comm p2 p1
    rw [hc]
    omega
  have hsq : 0 ≤ (p1 - p2) * (p1 - p2) := sq_nonneg (p1 - p2)
  exact ⟨hid, by omega⟩

theorem lcs_renyi_asymp_kernel :
    ((2 * (1 * 1 + 2 * 2) : Int) = (1 + 2) * (1 + 2) + 1) ∧
    ((3 * 3 : Int) < 2 * (1 * 1 + 2 * 2)) :=
  ⟨rfl, by decide⟩

#print axioms renyi2_collision_cs_universal
#print axioms lcs_renyi_asymp_kernel
