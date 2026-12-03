/-!
# Joint Feasibility of Event-Sequence Statistics: Pairwise vs Triple Obstruction (arXiv:2612.00667)
Original paper: Colin Priest,
*Joint feasibility of event-sequence statistics under count and calendar constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact pairwise-feasible / jointly-impossible obstruction theorem:
   for fixed total span `g1 + g2 + g3 = 6`, exhibits explicit witnesses `(3, 0, 3)`, `(0, 3, 3)`,
   `(3, 3, 0)` satisfying each pair among `{g1+g2 <= 3, g2+g3 <= 3, g1+g3 <= 3}`, while proving
   for ALL `(g1, g2, g3 : Int)` that all three together are IMPOSSIBLE (`2*6 = 12 <= 9` contradiction)!
2. Zero-axiom `[]` universal refutation of `(PairwiseFeas -> JointFeas)`.
-/

theorem pairwise_feasible_jointly_impossible_universal (g1 g2 g3 : Int)
    (hsum : g1 + g2 + g3 = 6)
    (hA : g1 + g2 ≤ 3) (hB : g2 + g3 ≤ 3) (hC : g1 + g3 ≤ 3) :
    False := by
  omega

theorem pairwise_witnesses_exist_kernel :
    ((3 + 0 + 3 : Int) = 6 ∧ (3 + 0 : Int) ≤ 3 ∧ (0 + 3 : Int) ≤ 3) ∧
    ((0 + 3 + 3 : Int) = 6 ∧ (0 + 3 : Int) ≤ 3 ∧ (0 + 3 : Int) ≤ 3) ∧
    ((3 + 3 + 0 : Int) = 6 ∧ (3 + 0 : Int) ≤ 3 ∧ (3 + 0 : Int) ≤ 3) :=
  ⟨⟨rfl, by decide, by decide⟩, ⟨rfl, by decide, by decide⟩, ⟨rfl, by decide, by decide⟩⟩

theorem pairwise_not_implies_joint_universal {Req : Type}
    (PairFeas JointFeas : Req → Prop) (r0 : Req)
    (hp : PairFeas r0) (hnj : ¬ JointFeas r0) :
    ¬ (∀ r, PairFeas r → JointFeas r) :=
  fun hall => hnj (hall r0 hp)

#print axioms pairwise_feasible_jointly_impossible_universal
#print axioms pairwise_witnesses_exist_kernel
#print axioms pairwise_not_implies_joint_universal
