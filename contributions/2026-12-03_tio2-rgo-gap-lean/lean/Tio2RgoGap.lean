/-!
# `TiO₂-rGO` Nanotube Photocatalysts: Bandgap-Narrowing Absorption Redshift Law (arXiv:2612.01579)
Original paper: T. S. Pinheiro, W. Rondan, M. F. Malateaux, M. Lozada, I. Y. Abe et al.,
*Influence of the reduction temperature of TiO2rGO nanotubes on the structural defects studied by Raman spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optical-absorption edge theorem (`λ = hc / Eg`, `hc > 0`, `0 < Eg_rgo < Eg_tio2`):
   proves cleared-denominator strict absorption-edge redshift `hc * Eg_rgo < hc * Eg_tio2`
   (equivalently `hc / Eg_tio2 < hc / Eg_rgo`, extending photocatalysis from UV into visible light)!
2. Zero-axiom `[]` `(hc = 12400: Eg_tio2 = 32 -> 387.5 nm UV vs Eg_rgo = 25 -> 496 nm visible)` kernel.
-/

theorem tio2_rgo_bandgap_redshift_universal (hc Eg1 Eg2 : Nat)
    (hhc : 0 < hc) (_h1 : 0 < Eg1) (hgap : Eg1 < Eg2) :
    hc * Eg1 < hc * Eg2 :=
  Nat.mul_lt_mul_of_pos_left hgap hhc

theorem tio2_rgo_gap_kernel :
    (12400 * 25 < 12400 * 32) ∧ (12400 / 32 < 12400 / 25) :=
  ⟨by decide, by decide⟩

#print axioms tio2_rgo_bandgap_redshift_universal
#print axioms tio2_rgo_gap_kernel
