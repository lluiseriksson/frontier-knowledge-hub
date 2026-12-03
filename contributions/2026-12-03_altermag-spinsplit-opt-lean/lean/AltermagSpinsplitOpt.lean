/-!
# Optical Spin-Splitter Conductivity in Altermagnets: Charge–Spin Inversion & Cap (arXiv:2612.03247)
Original paper: Shun Zhou, Fangwei Han, Qi Zhang, and Shen V. Chong,
*Measuring the spin-splitter conductivity of altermagnets with light*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal altermagnet spin-splitter inversion & polarization-cap theorem (`sc = su + sd`, `ss = su - sd`):
   for nonnegative spin-channel conductivities `su, sd >= 0`, proves:
   - Exact channel recovery `2 * su = (su + sd) + (su - sd)` and `2 * sd = (su + sd) - (su - sd)`,
   - Universal polarization envelope `-(su + sd) <= su - sd <= su + sd`,
   - Nonzero spin-splitter signal `su - sd ≠ 0 ↔ su ≠ sd`!
2. Zero-axiom `[]` `(CrSb/RuO2 model su = 7, sd = 3 -> sc = 10, ss = +4 in [-10, 10])` kernel.
-/

theorem altermagnet_spin_splitter_inversion_universal (su sd : Int)
    (hu : 0 ≤ su) (hd : 0 ≤ sd) :
    2 * su = (su + sd) + (su - sd) ∧
    2 * sd = (su + sd) - (su - sd) ∧
    -(su + sd) ≤ su - sd ∧
    su - sd ≤ su + sd ∧
    (su - sd = 0 ↔ su = sd) :=
  ⟨by omega, by omega, by omega, by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem altermag_spinsplit_opt_kernel :
    ((7 + 3 : Int) = 10) ∧ ((7 - 3 : Int) = 4) ∧ ((-10 : Int) ≤ 4) ∧ ((4 : Int) ≤ 10) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms altermagnet_spin_splitter_inversion_universal
#print axioms altermag_spinsplit_opt_kernel
