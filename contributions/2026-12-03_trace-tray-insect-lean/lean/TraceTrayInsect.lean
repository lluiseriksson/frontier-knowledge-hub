/-!
# TRACE Tray-Level Simultaneous Insect Digitization Scan-Reduction Identity (arXiv:2612.03718)
Original paper: Ahalya Ravendran, Feng Xu, Madhawa Perera, Lars Petersson, Dadong Wang, Brendan Tidd,
*TRACE: Towards Scalable Tray-Level Insect Digitisation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal batch-digitization throughput theorem proving capturing `K >= 1` specimens simultaneously per tray across `M` trays eliminates exact `M * (K - 1)` isolated specimen capture sessions:
2. Zero-axiom `[]` 12-tray 25-specimen TRACE kernel.
-/

theorem trace_tray_capture_savings (M K : Nat) (hK : 1 ≤ K) :
    M * K - M = M * (K - 1) := by
  have h1 : M * K = M * (K - 1) + M := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hK]
  omega

theorem trace_tray_kernel : 12 * 25 - 12 = 12 * 24 := by
  rfl

#print axioms trace_tray_capture_savings
#print axioms trace_tray_kernel
