/-!
# Romanized-Hindi vs English Open-Weight Safety-Asymmetry Gap Bound (arXiv:2612.05046)
Original paper: Bibek Nagpal, Shrisay Shandilya, Soham Kumar, Aditya Sharan, Yash Sinha, Dhruv Kumar,
*Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cross-Script Safety-Asymmetry Bound proving that whenever Romanized-Hindi refusals `rRh` trail English refusals `rEn` by positive gap `gap >= 1` (`rRh + gap = rEn <= nTot`), unsafe bypasses in Romanized Hindi strictly exceed English bypasses `nTot - rEn < nTot - rRh`:
2. Zero-axiom `[]` `(rRh = 72, gap = 22, rEn = 94, nTot = 100)` cross-script safety kernel.
-/

theorem rom_hindi_asym (rRh gap rEn nTot : Nat)
    (hGap : rRh + gap = rEn) (hPos : 1 ≤ gap) (hCap : rEn ≤ nTot) :
    rRh < rEn ∧ nTot - rEn < nTot - rRh := by
  exact ⟨by omega, by omega⟩

theorem rom_hindi_asym_kernel : 72 + 22 = 94 ∧ 100 - 94 < 100 - 72 := by
  exact ⟨rfl, by decide⟩

#print axioms rom_hindi_asym
#print axioms rom_hindi_asym_kernel
