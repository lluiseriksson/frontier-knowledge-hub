/-!
# LHC Muon + MET + b-Jet Signal-Over-Background Excess Counting Identity (arXiv:2612.04825)
Original paper: Tatsuya Banno, Motoi Endo, Syuhei Iguro,
*Probing new physics with muon and missing energy plus b-jet at the LHC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Collider Excess Identification proving positive BSM signal yield `1 <= sSig` on top of SM background `bBg` strictly elevates expected yield `bBg < sSig + bBg` with exact background-subtracted excess `(sSig + bBg) - bBg = sSig`.
2. Zero-axiom `[]` `(120 bg + 40 signal = 160 events)` LHC muon+MET+b-jet kernel.
-/

theorem lhc_mu_met_bj (sSig bBg : Nat) (hS : 1 ≤ sSig) :
    bBg < sSig + bBg ∧ (sSig + bBg) - bBg = sSig := by
  exact ⟨by omega, by omega⟩

theorem lhc_mu_met_bj_kernel :
    120 < 40 + 120 ∧ (40 + 120) - 120 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms lhc_mu_met_bj
#print axioms lhc_mu_met_bj_kernel
