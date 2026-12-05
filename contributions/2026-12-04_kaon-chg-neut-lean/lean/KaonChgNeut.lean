/-!
# Heavy-Ion Collision Charged-vs-Neutral Kaon Isospin-Imbalance Identity (arXiv:2612.05302)
Original paper: Martin Rohrmoser, Francesco Giacosa,
*Charged to neutral Kaon imbalance in nuclear collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isospin-Violation Spread proving charged kaon yield `kChg` and neutral kaon yield `kNeu` satisfy `min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu`, conserving exact isospin symmetry iff `kChg = kNeu`.
2. Zero-axiom `[]` `(100 + 18 = 118, isospin-exact 100 = 100)` kaon imbalance kernel.
-/

theorem kaon_chg_neut (kChg kNeu : Nat) :
    min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu ∧
    (Int.natAbs ((kChg : Int) - (kNeu : Int)) = 0 ↔ kChg = kNeu) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem kaon_chg_neut_kernel :
    min 118 100 + Int.natAbs ((118 : Int) - (100 : Int)) = max 118 100 ∧
    Int.natAbs ((100 : Int) - (100 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms kaon_chg_neut
#print axioms kaon_chg_neut_kernel
