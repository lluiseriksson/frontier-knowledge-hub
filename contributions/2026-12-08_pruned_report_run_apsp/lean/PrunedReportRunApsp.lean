namespace PrunedReportRunApsp

/-- APSP comparison work proxy `n * (n + m)`. -/
def rrWork (n m : Nat) : Nat := n * (n + m)

/-- APSP space proxy `n * n + m`. -/
def rrSpace (n m : Nat) : Nat := n * n + m

theorem triangle_ineq_relax {dST dSV dVT : Int} (h : dST <= dSV + dVT) (h0 : 0 <= dVT) :
    dST - dVT <= dSV := by
  have _ := h0
  have ha := Int.add_le_add_right h (-dVT)
  rw [Int.add_assoc dSV dVT (-dVT), Int.add_right_neg, Int.add_zero] at ha
  rw [← Int.sub_eq_add_neg (a := dST) (b := dVT)] at ha
  exact ha

theorem shortest_path_prefix_additive (dSV dVT dST : Int) (h : dST = dSV + dVT) :
    dST - dSV = dVT := by
  rw [h, Int.add_comm dSV dVT, Int.add_sub_cancel]

theorem heap_top_lower_invariant {hTop kap : Int} (h : kap <= hTop) :
    0 <= hTop - kap := Int.sub_nonneg.mpr h

theorem report_base_tight_at_round {hTop kap : Int} (h1 : kap <= hTop) (h2 : hTop <= kap) :
    hTop = kap := Int.le_antisymm h2 h1

theorem settled_list_growth (r n : Nat) (h : r <= n) : r - 1 <= n :=
  Nat.le_trans (Nat.sub_le r 1) h

theorem rrWork_eq_expanded (n m : Nat) : rrWork n m = n * n + n * m :=
  Nat.mul_add n n m

theorem rrSpace_le_rrWork (n m : Nat) (hn : 1 <= n) : rrSpace n m <= rrWork n m := by
  rw [rrWork_eq_expanded]
  dsimp [rrSpace]
  have hm : 1 * m <= n * m := Nat.mul_le_mul_right m hn
  rw [Nat.one_mul] at hm
  exact Nat.add_le_add_left hm (n * n)

theorem rrWork_monotone_edges {n m1 m2 : Nat} (h : m1 <= m2) :
    rrWork n m1 <= rrWork n m2 :=
  Nat.mul_le_mul_left n (Nat.add_le_add_left h n)

theorem rrWork_monotone_verts {n1 n2 m : Nat} (h : n1 <= n2) :
    rrWork n1 m <= rrWork n2 m :=
  Nat.mul_le_mul h (Nat.add_le_add_right h m)

theorem zero_self_distance (d : Int) (h : d = 0) : d + d = 0 := by
  rw [h, Int.add_zero]

theorem negative_cycle_witness {w : Int} (h : w < 0) : 0 < -w :=
  Int.neg_pos.mpr h

theorem no_negative_cycle_self {d : Int} (h : 0 <= d) : 0 <= 2 * d :=
  Int.mul_nonneg (by decide) h

theorem path_comparison_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_assoc a (-b) (b + -a), ← Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg a

theorem bellman_potential_reweight (w pU pV : Int) :
    (w + pU - pV) + (pV - pU) = w := by
  rw [Int.sub_eq_add_neg (a := w + pU) (b := pV), Int.sub_eq_add_neg (a := pV) (b := pU)]
  rw [Int.add_assoc (w + pU) (-pV) (pV + -pU), ← Int.add_assoc (-pV) pV (-pU), Int.add_left_neg, Int.zero_add]
  rw [Int.add_assoc w pU (-pU), Int.add_right_neg, Int.add_zero]

theorem predecessor_tree_edges (n : Nat) (hn : 1 <= n) : n - 1 < n := by
  have h1 := Nat.sub_add_cancel hn
  have hlt : n - 1 < (n - 1) + 1 := Nat.lt_succ_self (n - 1)
  rw [h1] at hlt
  exact hlt

theorem apsp_pair_count_sq (n : Nat) : 0 <= n * n := Nat.zero_le (n * n)

theorem ordered_prefix_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) : a <= c :=
  Int.le_trans h1 h2

theorem sparse_graph_work_bound (n : Nat) : rrWork n n = 2 * (n * n) := by
  dsimp [rrWork]
  rw [← Nat.two_mul n, Nat.mul_comm n (2 * n), Nat.mul_assoc 2 n n]

theorem dense_graph_edges_cap {m n : Nat} (h : m <= n * n) : m <= n * n + n :=
  Nat.le_trans h (Nat.le_add_right (n * n) n)

theorem iteration_round_budget (n : Nat) (hn : 1 <= n) : 0 < n := hn

end PrunedReportRunApsp
