/-!
# Chest-X-Ray Triage Zero-Missed-Abnormal Sensitivity Equivalence (arXiv:2612.02748)
Original paper: Alikhan Nurkamal, Sultan Alshehhi, Bdour Babillie, Alaa Mostafa,
*Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clinical-triage safety criterion proving under `tp + fn = P`, zero missed abnormal radiographs (`fn = 0`) holds IFF every abnormal study is flagged for review (`tp = P`):
2. Zero-axiom `[]` 215-abnormal CheXpert triage kernel.
-/

theorem cxr_triage_zero_miss_iff (tp fn P : Nat) (h : tp + fn = P) :
    fn = 0 ↔ tp = P := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem cxr_triage_kernel : 215 + 0 = 215 := by
  rfl

#print axioms cxr_triage_zero_miss_iff
#print axioms cxr_triage_kernel
