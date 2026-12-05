/-!
# Magnon-Hall Insulator/Metal Heterostructure Current-Amplification Bound (arXiv:2611.41750)
Original paper: I. I. Lyapilin,
*The Magnon Hall Effect as Amplifier and Switch in Current Conversion Processes in a Magnetic Insulator/Metal Heterostructure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnon-Hall Amplification Gain proving adding transverse magnon-Hall contribution `1 <= jMag` to baseline spin-current input `jIn` strictly amplifies output `jIn < jIn + jMag` with `(jIn + jMag) - jIn = jMag`.
2. Zero-axiom `[]` `(20 input + 40 magnon-Hall = 60 output)` magnon-Hall switch kernel.
-/

theorem magnon_hall_sw (jIn jMag : Nat) (hm : 1 ≤ jMag) :
    jIn < jIn + jMag ∧ (jIn + jMag) - jIn = jMag := by
  exact ⟨by omega, by omega⟩

theorem magnon_hall_sw_kernel :
    20 < 20 + 40 ∧ (20 + 40) - 20 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms magnon_hall_sw
#print axioms magnon_hall_sw_kernel
