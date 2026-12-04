/-!
# Environment-Aware Flood Event Selection Labeling Budget Bound (arXiv:2612.00052)
Original paper: Shammo Biswas, Md. Fahmid-Ul-Alam Juboraj, Md. Golam Rabiul Alam, Md. Ashraful Alam,
*Which Floods Should We Label? Environment-Aware Event Selection for Data-Efficient Flood Mapping*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Flood-Event Labeling-Budget Reduction proving positive skipped redundant floods `nSkip >= 1` under `nSel + nSkip = nPool` enforces `nSel < nPool`:
2. Zero-axiom `[]` `(25, 75, 100)` flood-selection kernel.
-/

theorem flood_event_sel (nSel nSkip nPool : Nat)
    (hPart : nSel + nSkip = nPool) (hPos : 1 ≤ nSkip) :
    nSel < nPool := by
  omega

theorem flood_event_kernel : 25 + 75 = 100 ∧ 25 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms flood_event_sel
#print axioms flood_event_kernel
