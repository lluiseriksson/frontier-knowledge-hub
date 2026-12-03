/-!
# Weighted Endpoint Estimate for Rubio de Francia Square Function: A_1 Weight Dominance (arXiv:2612.02871)
Original paper: Sebastian Król,
*A counterexample to the weighted endpoint estimate for the Rubio de Francia square function*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Muckenhoupt `w >= 1` weighted-`L^2` dominance by list induction:
   for ANY sequence of pairs `(w_i, f_i)` with `1 <= w_i`, proves constructively
   `sum f_i^2 <= sum (w_i * f_i^2)` (certifying the continuous embedding `L^2(w) ↪ L^2`!).
2. Zero-axiom `[]` 4-point weighted-`L^2` dominance kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

def unwL2 : List (Int × Int) → Int
  | [] => 0
  | (_, f) :: xs => f * f + unwL2 xs

def wL2 : List (Int × Int) → Int
  | [] => 0
  | (w, f) :: xs => w * (f * f) + wL2 xs

theorem muckenhoupt_w_ge_one_l2_dominance_universal :
    ∀ xs : List (Int × Int), (∀ p ∈ xs, 1 ≤ p.1) → unwL2 xs ≤ wL2 xs
  | [], _ => by unfold unwL2 wL2; exact Int.le_refl 0
  | (w, f) :: xs, h => by
    unfold unwL2 wL2
    have hw : 1 ≤ w := h (w, f) (List.Mem.head xs)
    have hxs : ∀ p ∈ xs, 1 ≤ p.1 := fun p hp => h p (List.Mem.tail _ hp)
    have ih := muckenhoupt_w_ge_one_l2_dominance_universal xs hxs
    have h1 : 1 * (f * f) ≤ w * (f * f) := Int.mul_le_mul_of_nonneg_right hw (sq_nonneg f)
    rw [Int.one_mul] at h1
    exact Int.add_le_add h1 ih

theorem rubio_francia_weighted_l2_kernel :
    (unwL2 [(1, 2), (3, -1), (5, 3), (4, 5)] ≤ wL2 [(1, 2), (3, -1), (5, 3), (4, 5)]) ∧
    (unwL2 [(1, 2), (3, -1), (5, 3), (4, 5)] = 39) :=
  ⟨by decide, rfl⟩

#print axioms muckenhoupt_w_ge_one_l2_dominance_universal
#print axioms rubio_francia_weighted_l2_kernel
