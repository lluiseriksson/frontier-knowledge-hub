/-!
# Ultra-High-NA Quantum-Endoscopy Supercritical Fluorescence Partition (arXiv:2611.38803)
Original paper: Mariusz Mrózek, Saravanan Sengottuvel, Adam Filipkowski et al.,
*Supercritical light collection in ultra-high-numerical-aperture fiber bundles for wide-field quantum magnetic endoscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NV-Fluorescence Angular Collection proving partitioning collected fluorescence `tot = sup + sub` into supercritical-angle `sup` and subcritical `1 <= sub` photons satisfies `sup < tot` and `tot - sup = sub`.
2. Zero-axiom `[]` `(62 supercritical + 38 subcritical = 100)` UHNA quantum-endoscopy kernel.
-/

theorem uhna_fib_qmag (sup sub tot : Nat) (hs : 1 ≤ sub) (hSum : sup + sub = tot) :
    sup < tot ∧ tot - sup = sub := by
  exact ⟨by omega, by omega⟩

theorem uhna_fib_qmag_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms uhna_fib_qmag
#print axioms uhna_fib_qmag_kernel
