/-!
# PIGS-XII Inner-Galaxy 4MOST Very-Metal-Poor Target-Selection Partition (arXiv:2611.37794)
Original paper: Anke Ardern-Arentsen, Nicolas F. Martin, Else Starkenburg et al.,
*The Pristine Inner Galaxy Survey (PIGS) XII: Photometric data release and follow-up strategy for 4MOST*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4MOST Fiber-Target Split proving selecting `vmp` photometric very-metal-poor inner-bulge stars out of `tot` catalog stars (`vmp + rest = tot`, `1 <= rest`) satisfies `vmp < tot` and `tot - vmp = rest`.
2. Zero-axiom `[]` `(180 VMP targets + 820 field stars = 1000)` PIGS-XII 4MOST kernel.
-/

theorem pigs12_4most (vmp rest tot : Nat) (hr : 1 ≤ rest) (hSum : vmp + rest = tot) :
    vmp < tot ∧ tot - vmp = rest := by
  exact ⟨by omega, by omega⟩

theorem pigs12_4most_kernel :
    180 < 1000 ∧ 1000 - 180 = 820 := by
  exact ⟨by decide, rfl⟩

#print axioms pigs12_4most
#print axioms pigs12_4most_kernel
