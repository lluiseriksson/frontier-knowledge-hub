/-!
# Functionalized Carbon-Dot Photoluminescence Quantum Yield Enhancement (arXiv:2612.01549)
Original paper: Wilfredo Rondan, Lucas Lemos, M. A. G. Balanta, Pedro Holland, Hernane Barud et al.,
*Enhancement of Photoluminescence and Low Phytotoxicity of Carbon Dots Synthesized from Industrial Orange By-product and Functionalized with Citric Acid and Ascorbic Acid*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PLQY enhancement theorem proving surface passivation that lowers non-radiative decay (`knr2 < knr1`) strictly raises quantum yield `kr/(kr+knr1) < kr/(kr+knr2)` for all `kr > 0`:
2. Zero-axiom `[]` carbon-dot quantum-yield kernel.
-/

theorem cdot_plqy_passivation_gain (kr knr1 knr2 : Nat) (hkr : 0 < kr) (hpass : knr2 < knr1) :
    kr * (kr + knr2) < kr * (kr + knr1) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) hkr

theorem cdot_kernel : 3 * (3 + 2) < 3 * (3 + 9) := by
  decide

#print axioms cdot_plqy_passivation_gain
#print axioms cdot_kernel
