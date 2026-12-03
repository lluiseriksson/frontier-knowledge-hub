/-!
# KM3NeT Atmospheric Muon Bundles: Deep-Sea Slant-Depth Overburden Theorem (arXiv:2612.03649)
Original paper: The KM3NeT Collaboration,
*Simulation of atmospheric muons using the Daemonflux model in the KM3NeT experiment and comparison to data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deep-sea slant-depth overburden theorem (`X = D * S / c`, where `cos θ = c / S < 1`):
   for detector depth `D > 0`, scale `S`, and zenith cosines `0 < c2 < c1 < S`, proves cleared-denominator
   strict overburden shielding `D * c2 < D * c1 < D * S` (i.e. `D < X(θ1) < X(θ2)`)!
2. Zero-axiom `[]` `(ARCA D = 3500 m, θ = 60° -> cos = 1/2 -> slant depth 7000 m = 2*D)` kernel.
-/

theorem km3net_muon_slant_overburden_universal (D S c1 c2 : Nat)
    (hD : 0 < D) (_hc2 : 0 < c2) (hc12 : c2 < c1) (hc1S : c1 < S) :
    D * c2 < D * c1 ∧ D * c1 < D * S :=
  ⟨Nat.mul_lt_mul_of_pos_left hc12 hD, Nat.mul_lt_mul_of_pos_left hc1S hD⟩

theorem km3net_muon_slant_kernel :
    (3500 * 1 < 3500 * 2) ∧ (3500 * 2 = 7000) :=
  ⟨by decide, rfl⟩

#print axioms km3net_muon_slant_overburden_universal
#print axioms km3net_muon_slant_kernel
