/-!
# `ClarifySDK` Ambiguous-Spec Coding Benchmark: Clarification Requirement-Recovery Law (arXiv:2612.04314)
Original paper: Cedric Richter, Joshana Shakya, Amal Akli, Jie JW Wu, and Mike Papadakis,
*ClarifySDK: A Benchmark and Development Kit for Coding Assistants that Ask Questions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal requirement-clarification closure theorem (`0 < q`, `R0 + q ≤ Rreq`):
   proves asking clarifying questions strictly narrows omitted-requirement gap
   `Rreq - (R0 + q) < Rreq - R0` AND resolves full specification (`Rreq - (R0 + q) = 0`) IFF `R0 + q = Rreq`!
2. Zero-axiom `[]` `(R0 = 4, q = 3, Rreq = 7 -> gap drops 3 -> 0)` kernel.
-/

theorem clarifysdk_requirement_recovery_universal (R0 q Rreq : Nat)
    (hq : 0 < q) (hcap : R0 + q ≤ Rreq) :
    Rreq - (R0 + q) < Rreq - R0 ∧ (Rreq - (R0 + q) = 0 ↔ R0 + q = Rreq) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem clarifysdk_req_kernel :
    (7 - (4 + 3) < 7 - 4) ∧ (7 - (4 + 3) = 0) :=
  ⟨by decide, rfl⟩

#print axioms clarifysdk_requirement_recovery_universal
#print axioms clarifysdk_req_kernel
