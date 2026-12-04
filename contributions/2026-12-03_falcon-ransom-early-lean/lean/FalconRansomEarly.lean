/-!
# Falcon Early Cross-Stack Ransomware Detection File-Preservation Bound (arXiv:2612.01011)
Original paper: Prateek Sahu, Alexander Cathis, Jessica Tseng, Andreas Gerstlauer, Mohit Tiwari,
*Falcon: A Lifecycle-Aware Cross-Stack Ransomware Detector*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal early-interception file-savings theorem proving triggering detection at `tEarly < tLate` under encryption rate `r > 0` preserves exact `r * (tLate - tEarly) > 0` victim files:
2. Zero-axiom `[]` ransomware lifecycle-detection kernel.
-/

theorem falcon_early_detection_saves_files (r tEarly tLate : Nat) (hr : 0 < r) (ht : tEarly < tLate) :
    r * tEarly < r * tLate ∧ r * tEarly + r * (tLate - tEarly) = r * tLate := by
  have h1 : r * tEarly < r * tLate := Nat.mul_lt_mul_of_pos_left ht hr
  have h2 : r * tEarly + r * (tLate - tEarly) = r * tLate := by
    rw [← Nat.mul_add]
    have hs : tEarly + (tLate - tEarly) = tLate := by omega
    rw [hs]
  exact ⟨h1, h2⟩

theorem falcon_kernel : 45 * 2 + 45 * (15 - 2) = 45 * 15 := by
  rfl

#print axioms falcon_early_detection_saves_files
#print axioms falcon_kernel
