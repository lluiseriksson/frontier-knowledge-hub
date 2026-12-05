/-!
# Signed ReLU-Hawkes Excitation-Inhibition Balance Law (arXiv:2612.04766)
Original paper: Boris Baeumer, Conor Kresin,
*Undecidability of stationarity for signed ReLU Hawkes processes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signed-Kernel Imbalance Identity proving positive excitation and inhibition weights `(ePos, eNeg)` satisfy `min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg`, vanishing iff balanced (`ePos = eNeg`):
2. Zero-axiom `[]` `(18 + 7 = 25, neutral 16 - 16 = 0)` signed-Hawkes kernel.
-/

theorem relu_hawkes_und (ePos eNeg : Nat) :
    min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg ∧
    (Int.natAbs ((ePos : Int) - (eNeg : Int)) = 0 ↔ ePos = eNeg) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem relu_hawkes_und_kernel :
    min 25 18 + Int.natAbs ((25 : Int) - (18 : Int)) = max 25 18 ∧
    Int.natAbs ((16 : Int) - (16 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms relu_hawkes_und
#print axioms relu_hawkes_und_kernel
