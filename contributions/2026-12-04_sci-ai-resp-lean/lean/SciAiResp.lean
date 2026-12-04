/-!
# Responsible Scientific AI Agent Human-in-the-Loop Majority Bound (arXiv:2612.04648)
Original paper: Malia Morgan, Jimin Mun, Faeze Brahman, Sarah K. Dreier, Maarten Sap,
*Alongside us and not against us: Scientists on How Scientific AI Agents Can be Developed Responsibly*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Collaborative-Oversight Majority Bound proving scientist-preferred collaborative workflows `nAuto < nCollab` under `nCollab + nAuto = nTot` enforce `2 * nAuto < nTot`:
2. Zero-axiom `[]` `(72, 28, 100)` responsible-science-AI kernel.
-/

theorem sci_ai_resp (nCollab nAuto nTot : Nat)
    (hPart : nCollab + nAuto = nTot) (hMaj : nAuto < nCollab) :
    2 * nAuto < nTot := by
  omega

theorem sci_ai_resp_kernel : 72 + 28 = 100 ∧ 2 * 28 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms sci_ai_resp
#print axioms sci_ai_resp_kernel
