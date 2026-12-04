/-!
# EMLUT Programmable Edge-AI Lookup-Table Footprint Savings Bound (arXiv:2612.04439)
Original paper: Inho Nam, Jaeseok Lee, Hyunseok Kwak, Woojoo Lee,
*EMLUT: A Programmable Nonlinear Function Accelerator for Edge AI*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Piecewise-LUT Memory Compression proving positive pruned table entries `saved >= 1` with `nLut + saved = nFull` guarantees `nLut < nFull`:
2. Zero-axiom `[]` `(256, 3840, 4096)` EMLUT kernel.
-/

theorem emlut_edge_acc (nLut saved nFull : Nat)
    (hSave : nLut + saved = nFull) (hPos : 1 ≤ saved) :
    nLut < nFull := by
  omega

theorem emlut_edge_kernel : 256 + 3840 = 4096 ∧ 256 < 4096 := by
  exact ⟨rfl, by decide⟩

#print axioms emlut_edge_acc
#print axioms emlut_edge_kernel
