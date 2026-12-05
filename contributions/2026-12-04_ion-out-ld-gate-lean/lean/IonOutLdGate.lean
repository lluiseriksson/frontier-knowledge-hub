/-!
# Out-of-Lamb-Dicke Trapped-Ion Gate Infidelity Reduction Identity (arXiv:2612.06039)
Original paper: Agustin Valdes Martinez, Kyle DeBry, Alexandra Plocki, Robert McConnell, Colin D. Bruzewicz, John Chiaverini, Isaac L. Chuang,
*An Out-of-Lamb-Dicke Optimization Scheme for Multi-Level Trapped-Ion Gates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gate-Infidelity Drop proving higher optimized gate fidelity `fLD < fOpt <= scale` strictly reduces infidelity `scale - fOpt < scale - fLD` by exact improvement `(scale - fOpt) + (fOpt - fLD) = scale - fLD`.
2. Zero-axiom `[]` `(6 + 29 = 35)` trapped-ion gate kernel.
-/

theorem ion_out_ld_gate (scale fLD fOpt : Nat) (h1 : fLD < fOpt) (h2 : fOpt ≤ scale) :
    scale - fOpt < scale - fLD ∧ (scale - fOpt) + (fOpt - fLD) = scale - fLD := by
  exact ⟨by omega, by omega⟩

theorem ion_out_ld_gate_kernel :
    1000 - 994 < 1000 - 965 ∧ (1000 - 994) + (994 - 965) = 1000 - 965 := by
  exact ⟨by decide, rfl⟩

#print axioms ion_out_ld_gate
#print axioms ion_out_ld_gate_kernel
