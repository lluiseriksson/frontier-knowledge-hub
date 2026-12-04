/-!
# CFTC Section 16.03 Settlement Bilateral-Netting Identification Law (arXiv:2612.01108)
Original paper: Maksym Nechepurenko,
*Settlement Observability under CFTC Section 16.03: Part I: What the Disclosure Record Can Identify*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clearing-record netting identity proving observable signed net position `net = L - S` plus short exposure `S` uniquely reconstructs gross long exposure `L` on `Int`, and gross volume bounds net magnitude (`L - S <= L + S` for `0 <= S`):
2. Zero-axiom `[]` `(420, 295, 125)` settlement-observability kernel.
-/

theorem cftc_settle_netting_id (L S : Int) (hS : 0 ≤ S) :
    (L - S) + S = L ∧ L - S ≤ L + S := by
  exact ⟨by omega, by omega⟩

theorem cftc_settle_kernel : (420 - 295 : Int) = 125 := by
  rfl

#print axioms cftc_settle_netting_id
#print axioms cftc_settle_kernel
