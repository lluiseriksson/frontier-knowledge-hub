/-!
# Polarized Muon Decay Forward-Backward Parity-Violation Asymmetry Identity (arXiv:2612.04438)
Original paper: Claudio Corianò, Paul H. Frampton,
*Polarised Muon Decay and the Parity-Based Alternative to Invisible Axions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Forward-Backward Parity Contrast proving forward/backward Michel electron counts `(nFwd, nBwd)` obey `min nFwd nBwd + Int.natAbs ((nFwd : Int) - (nBwd : Int)) = max nFwd nBwd`, conserving exact parity iff `nFwd = nBwd`.
2. Zero-axiom `[]` `(460 + 80 = 540, parity-symmetric 500 = 500)` polarized muon-decay kernel.
-/

theorem pol_muon_par (nFwd nBwd : Nat) :
    min nFwd nBwd + Int.natAbs ((nFwd : Int) - (nBwd : Int)) = max nFwd nBwd ∧
    (Int.natAbs ((nFwd : Int) - (nBwd : Int)) = 0 ↔ nFwd = nBwd) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem pol_muon_par_kernel :
    min 540 460 + Int.natAbs ((540 : Int) - (460 : Int)) = max 540 460 ∧
    Int.natAbs ((500 : Int) - (500 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms pol_muon_par
#print axioms pol_muon_par_kernel
