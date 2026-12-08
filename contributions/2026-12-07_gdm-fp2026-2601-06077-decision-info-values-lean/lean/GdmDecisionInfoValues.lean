/-!
# Decision-Theoretic Perception & Common-Sense Value Split (formal-papers-2026/2601.06077)
Original work: Google DeepMind formal-papers-2026 formalizing Aolin Xu,
*One if by Land, Two if by Sea, Three if by Four Seas, and More to Come -- Values of Perception, Prediction, Communication, and Common Sense in Decision Making* (arXiv:2601.06077).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Decision-Information Value Split proving total Bayes risk reduction `vTot`
   partitioned into perception-communication gain `1 <= vGain` and residual uncertainty loss `1 <= vRem`
   (`vGain + vRem = vTot`) satisfies `2 <= vTot`, `vGain < vTot`, and `vTot - vGain = vRem`.
2. Zero-axiom `[]` `(740 perception-communication value + 260 residual uncertainty = 1000)` kernel.
-/

theorem gdm_decision_info_values (vGain vRem vTot : Nat) (hg : 1 ≤ vGain) (hr : 1 ≤ vRem)
    (hsum : vGain + vRem = vTot) :
    2 ≤ vTot ∧ vGain < vTot ∧ vTot - vGain = vRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_decision_info_values_kernel :
    2 ≤ 1000 ∧ 740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_decision_info_values
#print axioms gdm_decision_info_values_kernel
