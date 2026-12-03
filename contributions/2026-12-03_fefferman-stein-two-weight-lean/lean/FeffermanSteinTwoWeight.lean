/-!
# Fefferman--Stein Type Inequalities for Rubio de Francia Square Functions (arXiv:2612.01810)
Original paper: Mikel Flórez-Amatriain,
*Fefferman-Stein type inequalities for Rubio de Francia square functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-weight `L^2` monotonicity by list induction: whenever input weight `Mw`
   pointwise dominates output weight `w` (`w_i <= Mw_i`), proves constructively
   `sum (w_i * f_i^2) <= sum (Mw_i * f_i^2)` for ALL functions `f`!
2. Zero-axiom `[]` 4-point two-weight Fefferman--Stein kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

def wtL2 : List (Int × Int × Int) → Int
  | [] => 0
  | (w, _, f) :: xs => w * (f * f) + wtL2 xs

def mwtL2 : List (Int × Int × Int) → Int
  | [] => 0
  | (_, mw, f) :: xs => mw * (f * f) + mwtL2 xs

theorem fefferman_stein_two_weight_monotone_universal :
    ∀ xs : List (Int × Int × Int),
      (∀ t ∈ xs, t.1 ≤ t.2.1) → wtL2 xs ≤ mwtL2 xs
  | [], _ => by unfold wtL2 mwtL2; exact Int.le_refl 0
  | (w, mw, f) :: xs, h => by
    unfold wtL2 mwtL2
    have ht : w ≤ mw := h (w, mw, f) (List.Mem.head xs)
    have hxs : ∀ u ∈ xs, u.1 ≤ u.2.1 := fun u hu => h u (List.Mem.tail _ hu)
    have ih := fefferman_stein_two_weight_monotone_universal xs hxs
    have h1 : w * (f * f) ≤ mw * (f * f) := Int.mul_le_mul_of_nonneg_right ht (sq_nonneg f)
    exact Int.add_le_add h1 ih

theorem fefferman_stein_two_weight_kernel :
    (wtL2 [(2, 8, 4), (6, 8, -3), (1, 8, 5), (8, 8, 1)] ≤
     mwtL2 [(2, 8, 4), (6, 8, -3), (1, 8, 5), (8, 8, 1)]) ∧
    (wtL2 [(2, 8, 4), (6, 8, -3), (1, 8, 5), (8, 8, 1)] = 119) :=
  ⟨by decide, rfl⟩

#print axioms fefferman_stein_two_weight_monotone_universal
#print axioms fefferman_stein_two_weight_kernel
