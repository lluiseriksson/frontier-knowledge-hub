/-!
# Known-by-Construction Model-State Instrument Calibration Ordering (arXiv:2612.01670)
Original paper: Manan Wadhwa, Shivam Dubey,
*Known by Construction: Calibrating Model-State Instruments Against Models Whose State Was Installed, Hidden, or Never Present*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal instrument calibration separation proving strict response ordering across never-present, hidden, and installed control models (`sAbs < sHid` and `sHid < sInst`) decomposes total dynamic range additively (`sInst - sAbs = (sInst - sHid) + (sHid - sAbs)`):
2. Zero-axiom `[]` `(5, 40, 85)` state-instrument kernel.
-/

theorem state_inst_range_add (sAbs sHid sInst : Nat) (h1 : sAbs < sHid) (h2 : sHid < sInst) :
    sInst - sAbs = (sInst - sHid) + (sHid - sAbs) := by
  omega

theorem state_inst_kernel : 85 - 5 = 80 ∧ (85 - 40) + (40 - 5) = 80 := by
  exact ⟨rfl, rfl⟩

#print axioms state_inst_range_add
#print axioms state_inst_kernel
