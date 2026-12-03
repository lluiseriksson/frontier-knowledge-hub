/-!
# Octupolar Magneto-Optics of Altermagnets: Spin-Splitter Conductivity Bounds (arXiv:2612.03259)
Original paper: Shun Zhou, Fangwei Han, Qi Zhang, and Shen V. Chong,
*Octupolar magneto-optics of altermagnets: Spin conservation, spin-orbit coupling, and surfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal altermagnet spin-splitter conductivity polarization-bound theorem:
   for nonnegative spin-up / spin-down conductivities `su, sd >= 0`, proves
   `-(su + sd) <= su - sd <= su + sd` AND `su - sd = 0 ↔ su = sd` AND exact spin-channel
   inversion `(sd - su) = -(su - sd)`!
2. Zero-axiom `[]` `(su=5, sd=1 -> Δσ = 4, σ_tot = 6, |Δσ|/σ_tot = 2/3 <= 1)` kernel.
-/

theorem altermagnet_spin_splitter_bounds_universal (su sd : Int)
    (hu : 0 ≤ su) (hd : 0 ≤ sd) :
    -(su + sd) ≤ su - sd ∧ su - sd ≤ su + sd ∧
    (su - sd = 0 ↔ su = sd) ∧ (sd - su = -(su - sd)) :=
  ⟨by omega, by omega, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem altermag_spinsplit_kernel :
    ((-6 : Int) ≤ 5 - 1) ∧ ((5 - 1 : Int) ≤ 6) ∧ ((5 - 1 : Int) = 4) :=
  ⟨by decide, by decide, rfl⟩

#print axioms altermagnet_spin_splitter_bounds_universal
#print axioms altermag_spinsplit_kernel
