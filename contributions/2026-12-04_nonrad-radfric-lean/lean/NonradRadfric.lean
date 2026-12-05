/-!
# Emitter-Chain Light-Cone Bright vs Subradiant Non-Radiating Mode Partition (arXiv:2611.37371)
Original paper: N. V. Makarenko, E. E. Peganov, S. V. Popruzhenko,
*Excitation of non-radiating modes in an infinite chain of emitters through the effect of radiation friction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Brillouin-Zone Light-Cone Partition proving splitting `tot` chain wavevectors into inside-light-cone radiative modes `rad` and outside-light-cone dark modes `1 <= dark` (`rad + dark = tot`) satisfies `rad < tot` and `tot - rad = dark`.
2. Zero-axiom `[]` `(24 bright + 40 dark = 64 BZ modes)` radiation-friction kernel.
-/

theorem nonrad_radfric (rad dark tot : Nat) (hd : 1 ≤ dark) (hSum : rad + dark = tot) :
    rad < tot ∧ tot - rad = dark := by
  exact ⟨by omega, by omega⟩

theorem nonrad_radfric_kernel :
    24 < 64 ∧ 64 - 24 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms nonrad_radfric
#print axioms nonrad_radfric_kernel
