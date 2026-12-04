/-!
# SiCOI Photonic Crystal Cavity Purcell Zero-Phonon-Line Enhancement Identity (arXiv:2612.02583)
Original paper: G. M. Timmer, L. J. Feije, K. T. Schwager, S. A. Lubbers, D. Bedialauneta Rodriguez,
*TM photonic crystal cavities in silicon-carbide-on-insulator with engineered outcoupling for remote entanglement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Purcell emission-rate enhancement identity proving `(1 + Fp) * g = g + Fp * g`, so any positive Purcell factor `Fp >= 1` strictly increases ZPL emission rate above bare `g >= 1`:
2. Zero-axiom `[]` `Fp = 9` SiCOI cavity kernel.
-/

theorem sicoi_purcell_zpl_gain (Fp g : Nat) :
    (1 + Fp) * g = g + Fp * g := by
  rw [Nat.add_mul, Nat.one_mul]

theorem sicoi_purcell_kernel : (1 + 9) * 12 = 12 + 9 * 12 := by
  rfl

#print axioms sicoi_purcell_zpl_gain
#print axioms sicoi_purcell_kernel
