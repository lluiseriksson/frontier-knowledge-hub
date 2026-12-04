/-!
# Collective Intelligence Self-vs-Social Learning Convex Sandwich Bound (arXiv:2612.04916)
Original paper: Xinyu Zhang, Te Wu, Feng Fu,
*Shaping collective intelligence through information sharing between self-learning and social learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Self-Social Convex Blending Bound proving that mixing self-learning weight `wSelf` and social-learning weight `wSoc` (`wSelf + wSoc = wTot`) over ordered payoffs `qSelf <= qSoc` satisfies `wTot * qSelf <= wSelf * qSelf + wSoc * qSoc ∧ wSelf * qSelf + wSoc * qSoc <= wTot * qSoc`:
2. Zero-axiom `[]` `(30, 70, 100, 40, 80)` collective-intelligence kernel.
-/

theorem coll_intel_share (wSelf wSoc wTot qSelf qSoc : Nat)
    (hSum : wSelf + wSoc = wTot) (hOrd : qSelf ≤ qSoc) :
    wTot * qSelf ≤ wSelf * qSelf + wSoc * qSoc ∧
    wSelf * qSelf + wSoc * qSoc ≤ wTot * qSoc := by
  have h1 : wTot * qSelf = wSelf * qSelf + wSoc * qSelf := by
    rw [← hSum, Nat.add_mul]
  have h2 : wTot * qSoc = wSelf * qSoc + wSoc * qSoc := by
    rw [← hSum, Nat.add_mul]
  have hL : wSoc * qSelf ≤ wSoc * qSoc := Nat.mul_le_mul_left wSoc hOrd
  have hU : wSelf * qSelf ≤ wSelf * qSoc := Nat.mul_le_mul_left wSelf hOrd
  exact ⟨by omega, by omega⟩

theorem coll_intel_kernel :
    100 * 40 ≤ 30 * 40 + 70 * 80 ∧ 30 * 40 + 70 * 80 ≤ 100 * 80 := by
  exact ⟨by decide, by decide⟩

#print axioms coll_intel_share
#print axioms coll_intel_kernel
