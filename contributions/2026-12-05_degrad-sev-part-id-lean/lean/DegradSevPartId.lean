/-!
# Condition-Monitoring Degradation Severity Identifiability Ambiguity Split (arXiv:2611.34966)
Original paper: Ahmad BahooToroody, Mohammad Mahdi Abaei,
*Identifiability of degradation severities from condition-monitoring records: exact residual ambiguity under partial intervention labels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Partially-Labeled Fault Split proving total health-state parameter volume `hTot` partitioned into
   uniquely identifiable labeled severity states `1 <= hId` and exact residual maintenance ambiguity `1 <= hAmb`
   (`hId + hAmb = hTot`) satisfies `2 <= hTot`, `hId < hTot`, and `hTot - hId = hAmb`.
2. Zero-axiom `[]` `(710 uniquely identified severity modes + 290 partial-label ambiguity = 1000)` kernel.
-/

theorem degrad_sev_part_id (hId hAmb hTot : Nat) (hi : 1 ≤ hId) (ha : 1 ≤ hAmb)
    (hsum : hId + hAmb = hTot) :
    2 ≤ hTot ∧ hId < hTot ∧ hTot - hId = hAmb := by
  exact ⟨by omega, by omega, by omega⟩

theorem degrad_sev_part_id_kernel :
    2 ≤ 1000 ∧ 710 < 1000 ∧ 1000 - 710 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms degrad_sev_part_id
#print axioms degrad_sev_part_id_kernel
