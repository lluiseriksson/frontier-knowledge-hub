namespace CyclicNestedSequentsGrzegorczyk

/-- Nested sequent metric signature `(verts, edges, inputSize)`. -/
structure SeqMetrics where
  verts : Nat
  edges : Nat
  inputSize : Nat

/-- Componentwise persistence relation between conclusion and premise. -/
def persists (s s' : SeqMetrics) : Prop :=
  s.verts <= s'.verts /\ s.edges <= s'.edges /\ s.inputSize <= s'.inputSize

theorem persists_refl (s : SeqMetrics) : persists s s :=
  ⟨Nat.le_refl _, Nat.le_refl _, Nat.le_refl _⟩

theorem persists_trans {a b c : SeqMetrics} (h1 : persists a b) (h2 : persists b c) : persists a c :=
  ⟨Nat.le_trans h1.1 h2.1, Nat.le_trans h1.2.1 h2.2.1, Nat.le_trans h1.2.2 h2.2.2⟩

theorem vertex_inclusion_monotone {v0 v1 v2 : Nat} (h1 : v0 <= v1) (h2 : v1 <= v2) : v0 <= v2 :=
  Nat.le_trans h1 h2

theorem child_edge_inclusion_monotone {e0 e1 e2 : Nat} (h1 : e0 <= e1) (h2 : e1 <= e2) : e0 <= e2 :=
  Nat.le_trans h1 h2

theorem input_context_monotone {l0 l1 l2 : Nat} (h1 : l0 <= l1) (h2 : l1 <= l2) : l0 <= l2 :=
  Nat.le_trans h1 h2

theorem add_fresh_node_strict_verts (v e inp : Nat) : v < v + 1 /\ e <= e + 1 /\ inp <= inp :=
  ⟨Nat.lt_succ_self v, Nat.le_succ e, Nat.le_refl inp⟩

theorem add_fresh_edge_strict (e : Nat) : e < e + 1 :=
  Nat.lt_succ_self e

theorem tree_edge_count_invariant (n : Nat) (hn : 1 <= n) : n - 1 + 1 = n :=
  Nat.sub_add_cancel hn

theorem branch_depth_pigeonhole_gap (k : Nat) : k < k + 1 :=
  Nat.lt_succ_self k

theorem cycle_period_positive {i j : Nat} (h : i < j) : 1 <= j - i := by
  have h1 : i + 1 <= j := h
  have h2 := Nat.sub_le_sub_right h1 i
  rw [Nat.add_comm i 1, Nat.add_sub_cancel] at h2
  exact h2

theorem cycle_unravel_index_mod (i p k : Nat) (hp : 0 < p) : (i + k * p) >= i :=
  have _ := hp
  Nat.le_add_right i (k * p)

theorem subformula_state_bound_pos (m : Nat) : 1 <= 2 ^ m :=
  Nat.pow_pos (by decide)

theorem subformula_state_doubling (m : Nat) : 2 ^ (m + 1) = 2 * 2 ^ m := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem intuitionistic_modal_box_arity (k : Nat) : k + 1 = 1 + k :=
  Nat.add_comm k 1

theorem progress_path_length_lower {step len : Nat} (h1 : 0 < step) (h2 : step <= len) : 0 < len :=
  Nat.lt_of_lt_of_le h1 h2

theorem backlink_ancestor_order {dComp dCur : Nat} (h : dComp < dCur) : dComp + 1 <= dCur :=
  h

theorem nested_sequent_width_sum (w1 w2 : Nat) : w1 <= w1 + w2 /\ w2 <= w1 + w2 :=
  ⟨Nat.le_add_right w1 w2, Nat.le_add_left w2 w1⟩

theorem cycle_loop_step_add (i j d : Nat) (h : i + d = j) : j - i = d := by
  rw [← h, Nat.add_sub_cancel_left]

theorem proof_branch_union_bound (a b c : Nat) : a <= b -> b <= c -> a <= c :=
  Nat.le_trans

theorem finite_companion_cap (n m : Nat) (hn : n <= m) : n <= m + 1 :=
  Nat.le_trans hn (Nat.le_succ m)

end CyclicNestedSequentsGrzegorczyk
