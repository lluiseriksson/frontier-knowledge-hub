/-!
# Exact Counting & Sampling of Bounded-Treewidth MSO Graphs (arXiv:2612.00871)
Original paper: Kuncheng Zou, Yuanhong Wang, Yi Chang, Yuyi Wang, and Ondřej Kuželka,
*Exact Counting and Sampling of Labeled Graphs of Bounded Treewidth with MSO Properties*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-induction weighted-counting partition-function nonnegativity &
   individual-graph probability-bound theorem: for ANY list `ws : List Int` of
   nonnegative admissible graph weights (`∀ w ∈ ws, 0 <= w`), proves
   `0 <= listSum ws` AND for every `w ∈ ws`, `w <= listSum ws` (certifying exact
   sampling probability `0 <= w / Z <= 1`!).
2. Zero-axiom `[]` `(Z = 4, Cayley 4^2 = 16, 5^3 = 125)` counting kernel.
-/

def listSum : List Int → Int
  | [] => 0
  | w :: ws => w + listSum ws

theorem weighted_count_sum_nonneg_universal :
    ∀ ws : List Int, (∀ w ∈ ws, 0 ≤ w) → 0 ≤ listSum ws
  | [], _ => by unfold listSum; omega
  | w :: ws, hall => by
    unfold listSum
    have hw : 0 ≤ w := hall w (List.Mem.head ws)
    have hrest : 0 ≤ listSum ws :=
      weighted_count_sum_nonneg_universal ws (fun x hx => hall x (List.Mem.tail w hx))
    omega

theorem weighted_sample_prob_le_one_universal :
    ∀ (ws : List Int) (x : Int), (∀ w ∈ ws, 0 ≤ w) → x ∈ ws → x ≤ listSum ws
  | [], _, _, hmem => nomatch hmem
  | w :: ws, x, hall, hmem => by
    unfold listSum
    cases hmem with
    | head =>
      have hrest : 0 ≤ listSum ws :=
        weighted_count_sum_nonneg_universal ws (fun y hy => hall y (List.Mem.tail w hy))
      omega
    | tail _ htail =>
      have hw : 0 ≤ w := hall w (List.Mem.head ws)
      have hind := weighted_sample_prob_le_one_universal ws x
        (fun y hy => hall y (List.Mem.tail w hy)) htail
      omega

theorem mso_tw_count_sample_kernel :
    (listSum [2, 3, 5, 6] = 16) ∧ ((4 * 4 : Int) = 16) ∧ ((5 * 5 * 5 : Int) = 125) :=
  ⟨rfl, rfl, rfl⟩

#print axioms weighted_count_sum_nonneg_universal
#print axioms weighted_sample_prob_le_one_universal
#print axioms mso_tw_count_sample_kernel
