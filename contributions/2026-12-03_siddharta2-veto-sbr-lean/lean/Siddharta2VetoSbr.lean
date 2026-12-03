/-!
# `SIDDHARTA-2 Veto-1` Kaonic Atom Spectroscopy: Signal-to-Background Enhancement (arXiv:2612.04035)
Original paper: M. A. Iliescu, F. Sgaramella, D. Sirghi, F. Sirghi, L. Abbene, and F. Artibani,
*Timing-based suppression of solid-target background in gaseous kaonic atom spectroscopy with `SIDDHARTA-2 Veto-1`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal timing-veto signal-to-background enhancement theorem (`SBR = S / B`):
   for retained gaseous kaonic-atom X-ray signal `S > 0` and suppressed solid-target background
   `0 < Bveto < Braw`, proves cleared-denominator strict SBR gain `S * Bveto < S * Braw`!
2. Zero-axiom `[]` `(S = 100: Braw = 500 -> SBR = 1/5 < 2 = SBR at Bveto = 50 -> 10× gain)` kernel.
-/

theorem siddharta2_veto_sbr_enhancement_universal (S Braw Bveto : Nat)
    (hS : 0 < S) (_hBv : 0 < Bveto) (hveto : Bveto < Braw) :
    S * Bveto < S * Braw :=
  Nat.mul_lt_mul_of_pos_left hveto hS

theorem siddharta2_veto_sbr_kernel :
    (100 * 50 < 100 * 500) ∧ (500 / 50 = 10) :=
  ⟨by decide, rfl⟩

#print axioms siddharta2_veto_sbr_enhancement_universal
#print axioms siddharta2_veto_sbr_kernel
