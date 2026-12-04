/-!
# Composite Cure-Cycle Surrogate Break-Even Reuse Conservation (arXiv:2612.03173)
Original paper: Joshua Gibson, Andrew Couch, Cheng Chen,
*What Parameter and Boundary-Operator Revisions Cost a Physics-Informed Surrogate: Break-Even Reuse in Composite Cure-Cycle Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal break-even amortization equivalence proving across `K` cure-cycle solves with per-solve FEM cost `cFem >= cInf`, surrogate reuse beats pure FEM (`cTrain + cRev + K * cInf <= K * cFem`) IFF fixed training-plus-revision overhead `cTrain + cRev` fits inside per-solve savings `K * (cFem - cInf)`:
2. Zero-axiom `[]` `(4000, 1000, 2, 500, 12)` aerospace cure-cycle kernel.
-/

theorem pinn_cure_breakeven_iff (cTrain cRev cInf cFem K : Nat) (h : cInf ≤ cFem) :
    cTrain + cRev + K * cInf ≤ K * cFem ↔ cTrain + cRev ≤ K * (cFem - cInf) := by
  have hmul : K * (cFem - cInf) + K * cInf = K * cFem := by
    rw [← Nat.mul_add, Nat.sub_add_cancel h]
  exact ⟨fun hle => by omega, fun hle => by omega⟩

theorem pinn_cure_kernel : 4000 + 1000 + 12 * 2 ≤ 12 * 500 := by
  decide

#print axioms pinn_cure_breakeven_iff
#print axioms pinn_cure_kernel
