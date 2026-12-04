/-!
# Emergency Cauda Equina Synthetic-MRI-from-CT Triage-Time Reduction Bound (arXiv:2612.05332)
Original paper: Paul Banahan, Prateek Mathur, Jane Burns, Aonghus Lawlor, Peter MacMahon,
*Redefining Emergency Spinal Imaging Pathways: A Feasibility Study using Synthetic MRI from CT in the Diagnosis of Cauda Equina Syndrome*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Emergency-Triage Turnaround Savings proving CT-plus-synthesis triage `tSyn` saving `tSave >= 1` minutes vs conventional emergency MRI wait `tMri` (`tSyn + tSave = tMri <= tWin`) increases surgical decompression window `tWin - tMri < tWin - tSyn`:
2. Zero-axiom `[]` `(tSyn = 15, tSave = 90, tMri = 105, tWin = 240)` Cauda-Equina triage kernel.
-/

theorem ct2mri_cauda_eq (tSyn tSave tMri tWin : Nat)
    (hPath : tSyn + tSave = tMri) (hPos : 1 ≤ tSave) (hWin : tMri ≤ tWin) :
    tSyn < tMri ∧ tWin - tMri < tWin - tSyn := by
  exact ⟨by omega, by omega⟩

theorem ct2mri_kernel : 15 + 90 = 105 ∧ 240 - 105 < 240 - 15 := by
  exact ⟨rfl, by decide⟩

#print axioms ct2mri_cauda_eq
#print axioms ct2mri_kernel
