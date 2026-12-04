/-!
# SynPath-MAS Emergency-Department Clinical-Pathway Length-of-Stay Budget (arXiv:2612.01897)
Original paper: Jingyao Cai, Bao Huarui, William Poulett, Jonathan Pearson, Xiaowan Li, Xiaosong Yang,
*SynPath-MAS: Multi-Agent Generation of Patient-Specific Clinical Pathways After Emergency Department Admission*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clinical-pathway timing conservation proving triage, diagnostic workup, and intervention durations (`tTri + tDiag + tTrt = tLOS`) bound every individual ED phase (`tTri <= tLOS ∧ tDiag <= tLOS ∧ tTrt <= tLOS`):
2. Zero-axiom `[]` `(15, 45, 90, 150 min)` SynPath-MAS kernel.
-/

theorem synpath_ed_los_budget (tTri tDiag tTrt tLOS : Nat) (h : tTri + tDiag + tTrt = tLOS) :
    tTri ≤ tLOS ∧ tDiag ≤ tLOS ∧ tTrt ≤ tLOS := by
  exact ⟨by omega, by omega, by omega⟩

theorem synpath_ed_kernel : 15 + 45 + 90 = 150 := by
  rfl

#print axioms synpath_ed_los_budget
#print axioms synpath_ed_kernel
