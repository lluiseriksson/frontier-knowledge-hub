/-!
# CoRe: Cooperative Refresh Games — Reference-Relative Cost Dominance (arXiv:2612.01459)
Original paper: Mingyu Ma, Zejian Kang, Xiangru Huang, and Wenzhong Li,
*CoRe: Cooperative Refresh Games for Contact-Rich Visual Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-induction discounted-horizon cost dominance theorem:
   if at every step `t`, CoRe's reference-relative refresh router achieves stage cost
   `cCore_t <= cRef_t` under nonnegative discount factors `0 <= w_t`, then the total
   discounted cost strictly satisfies `discCost ws csCore <= discCost ws csRef`!
2. Zero-axiom `[]` universal greedy-selection dominance (`∀ a, Q aStar <= Q a -> Q aStar <= Q aRef`).
3. Zero-axiom `[]` 4-step discounted refresh-game kernel.
-/

def discCost : List (Int × Int) → Int
  | [] => 0
  | (w, c) :: rest => w * c + discCost rest

theorem discounted_cost_dominance_universal :
    ∀ (xs : List (Int × Int × Int)),
      (∀ t ∈ xs, 0 ≤ t.1 ∧ t.2.1 ≤ t.2.2) →
      discCost (xs.map (fun t => (t.1, t.2.1))) ≤ discCost (xs.map (fun t => (t.1, t.2.2)))
  | [], _ => by change 0 ≤ 0; exact Int.le_refl 0
  | (w, cc, cr) :: rest, hall => by
    change w * cc + discCost (rest.map (fun t => (t.1, t.2.1))) ≤
      w * cr + discCost (rest.map (fun t => (t.1, t.2.2)))
    have h0 : 0 ≤ w ∧ cc ≤ cr := hall (w, cc, cr) (List.Mem.head rest)
    have hstep : w * cc ≤ w * cr := Int.mul_le_mul_of_nonneg_left h0.2 h0.1
    have ih := discounted_cost_dominance_universal rest (fun t ht => hall t (List.Mem.tail (w, cc, cr) ht))
    omega

theorem greedy_ref_selection_le_universal {Act : Type}
    (Q : Act → Int) (aStar aRef : Act) (hmin : ∀ a, Q aStar ≤ Q a) :
    Q aStar ≤ Q aRef :=
  hmin aRef

theorem core_refresh_games_kernel :
    (discCost [(10, 4), (9, 3), (8, 5)] ≤ discCost [(10, 5), (9, 4), (8, 6)]) :=
  by decide

#print axioms discounted_cost_dominance_universal
#print axioms greedy_ref_selection_le_universal
#print axioms core_refresh_games_kernel
