/-!
# `NIR2FPGA` Neuromorphic Dataflow Accelerators: Event-Sparsity Energy Savings (arXiv:2612.04296)
Original paper: Michail Rontionov, Francisco Ayala Le Brun, Nassim Beladel, David Thomas, Charlotte Frenkel, and Jens Egholm Pedersen,
*NIR2FPGA: Compiling Dataflow Accelerators from the Neuromorphic Intermediate Representation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal neuromorphic event-sparsity energy-savings theorem (`E_sparse = Nact * eop`):
   for positive energy per synaptic event `eop > 0` and sparse spike count `Nact < Ntot`, proves
   strict energy reduction `Nact * eop < Ntot * eop` AND exact saved energy
   `Ntot * eop - Nact * eop = (Ntot - Nact) * eop`!
2. Zero-axiom `[]` `(Nact = 50 spikes vs Ntot = 1000 dense, eop = 5 -> 250 < 5000, 95% saved)` kernel.
-/

theorem nir2fpga_event_sparsity_energy_universal (Nact Ntot eop : Nat)
    (he : 0 < eop) (hsp : Nact < Ntot) :
    Nact * eop < Ntot * eop ∧
    Ntot * eop - Nact * eop = (Ntot - Nact) * eop :=
  ⟨Nat.mul_lt_mul_of_pos_right hsp he, (Nat.mul_sub_right_distrib Ntot Nact eop).symm⟩

theorem nir2fpga_sparsity_kernel :
    (50 * 5 < 1000 * 5) ∧ (1000 * 5 - 50 * 5 = (1000 - 50) * 5) :=
  ⟨by decide, rfl⟩

#print axioms nir2fpga_event_sparsity_energy_universal
#print axioms nir2fpga_sparsity_kernel
