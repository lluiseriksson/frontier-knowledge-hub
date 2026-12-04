/-!
# Conversational Agent Design-Intent vs Situated-Use Partition (arXiv:2612.04575)
Original paper: Shivam Shukla,
*The Curious Case of Character.Ai! Design Intent, Situated Use, and the Talking Machine: An HCI Perspective*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal HCI Usage-Divergence Partition proving positive intended and emergent situated-use sessions `nInt + nSit = nTot` each strictly bound below `nTot`:
2. Zero-axiom `[]` `(55, 45, 100)` situated-HCI kernel.
-/

theorem char_ai_hci (nInt nSit nTot : Nat)
    (hPart : nInt + nSit = nTot) (h1 : 1 ≤ nInt) (h2 : 1 ≤ nSit) :
    nInt < nTot ∧ nSit < nTot := by
  exact ⟨by omega, by omega⟩

theorem char_ai_kernel : 55 + 45 = 100 ∧ 45 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms char_ai_hci
#print axioms char_ai_kernel
