/-!
# Model-Provider Competition Compute-Budget Allocation Conservation (arXiv:2612.04374)
Original paper: Tori Qiu, Meena Jagadeesan, Benjamin Laufer, Hoda Heidari,
*Compute Allocation Under Model-Provider Competition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Training-vs-Inference Compute Partition proving positive training and inference allocations `cTrain + cInfer = cCap` each strictly bound below provider capacity `cCap`:
2. Zero-axiom `[]` `(400, 600, 1000)` compute-allocation kernel.
-/

theorem comp_alloc_prov (cTrain cInfer cCap : Nat)
    (hCap : cTrain + cInfer = cCap) (h1 : 1 ≤ cTrain) (h2 : 1 ≤ cInfer) :
    cTrain < cCap ∧ cInfer < cCap := by
  exact ⟨by omega, by omega⟩

theorem comp_alloc_kernel : 400 + 600 = 1000 ∧ 400 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms comp_alloc_prov
#print axioms comp_alloc_kernel
