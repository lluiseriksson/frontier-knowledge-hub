/-!
# Retail Shoplifting Temporal Strided-Window Frame Coverage Bound (arXiv:2612.05594)
Original paper: Simone Ricci, Niccolò Biondi, Alberto Del Bimbo,
*Video Representation and Temporal Modeling for Shoplifting Detection in Retail Environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Strided-Clip Frame-Boundary Safety proving for video length `nF >= win` and stride `st >= 1`, the strided clip count `k = (nF - win) / st` fits strictly within video bounds `k * st + win <= nF`:
2. Zero-axiom `[]` `(((120 - 16) / 8) * 8 + 16 <= 120)` temporal-clip kernel.
-/

theorem retail_shoplift_vid (nF win st : Nat) (hW : win ≤ nF) :
    ((nF - win) / st) * st + win ≤ nF := by
  have hDiv : st * ((nF - win) / st) + (nF - win) % st = nF - win := Nat.div_add_mod (nF - win) st
  have hComm : ((nF - win) / st) * st = st * ((nF - win) / st) := Nat.mul_comm _ _
  omega

theorem retail_shoplift_vid_kernel : ((120 - 16) / 8) * 8 + 16 ≤ 120 := by
  decide

#print axioms retail_shoplift_vid
#print axioms retail_shoplift_vid_kernel
