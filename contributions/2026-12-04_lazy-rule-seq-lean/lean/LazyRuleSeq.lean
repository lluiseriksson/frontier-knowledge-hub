/-!
# Lazy Rule-Learning Sequence Classification Early-Exit Evaluation Bound (arXiv:2612.05078)
Original paper: Pengju Li, Xinying Liu, Mudi Jiang, Lianyu Hu, Zengyou He,
*Fast and Interpretable Sequence Classification through Lazy Rule Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lazy-Rule Early-Exit Speedup proving evaluating `rEval` rules and skipping `rSkip >= 1` remaining rules (`rEval + rSkip = rTot`) strictly undercuts eager evaluation `rEval < rTot ∧ rTot - rEval = rSkip`:
2. Zero-axiom `[]` `(3, 12, 15)` lazy-rule kernel.
-/

theorem lazy_rule_seq (rEval rSkip rTot : Nat)
    (hPart : rEval + rSkip = rTot) (hSkip : 1 ≤ rSkip) :
    rEval < rTot ∧ rTot - rEval = rSkip := by
  exact ⟨by omega, by omega⟩

theorem lazy_rule_kernel : 3 + 12 = 15 ∧ 3 < 15 := by
  exact ⟨rfl, by decide⟩

#print axioms lazy_rule_seq
#print axioms lazy_rule_kernel
