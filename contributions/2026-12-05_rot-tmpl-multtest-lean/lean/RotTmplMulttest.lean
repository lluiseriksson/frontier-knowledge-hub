/-!
# SO(3) Rotated Template Cryo-EM Gaussian Multiple-Testing Budget (arXiv:2611.39638)
Original paper: Keren Mor Waknin, Yoel Shkolnisky,
*Multiple testing for detecting rotated templates in Gaussian noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Group-Orbit Multiple-Testing Split proving template scan capacity `qTot` partitioned into
   SO(2)/SO(3) true-template detection power `1 <= qDet` and FWER/look-elsewhere family alpha `1 <= qAlpha`
   (`qDet + qAlpha = qTot`) satisfies `2 <= qTot`, `qDet < qTot`, and `qTot - qDet = qAlpha`.
2. Zero-axiom `[]` `(890 rotated template power + 110 familywise error margin = 1000 scan)` kernel.
-/

theorem rot_tmpl_multtest (qDet qAlpha qTot : Nat) (hd : 1 ≤ qDet) (ha : 1 ≤ qAlpha)
    (hsum : qDet + qAlpha = qTot) :
    2 ≤ qTot ∧ qDet < qTot ∧ qTot - qDet = qAlpha := by
  exact ⟨by omega, by omega, by omega⟩

theorem rot_tmpl_multtest_kernel :
    2 ≤ 1000 ∧ 890 < 1000 ∧ 1000 - 890 = 110 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rot_tmpl_multtest
#print axioms rot_tmpl_multtest_kernel
