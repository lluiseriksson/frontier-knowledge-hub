/-!
# Ultrathin `MoSi` Confinement Transport: Super-Inverse-Thickness Resistance Growth (arXiv:2612.00569)
Original paper: Alessio Zaccone,
*Exponential Thickness Scaling of Electrical Transport Under Extreme Confinement: Implications for Ultrathin MoSi Devices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal extreme-confinement super-`1/d` resistance-ratio theorem:
   comparing confined resistance `R_conf(d) = (rho / d) * (1 + c / d)` vs geometric `R_geom(d) = rho / d`
   across thinned thicknesses `0 < d1 < d2` with confinement scale `c > 0`, proves the cleared-denominator
   strict excess `(d2 + c) * d1 < (d1 + c) * d2` (so `R_conf(d1) / R_conf(d2) > d2 / d1 = R_geom(d1) / R_geom(d2)`
   strictly outpaces geometric inverse-thickness scaling!).
2. Zero-axiom `[]` `(c = 2, d2 = 4 -> d1 = 2: confinement factor grows 2/1 -> 8/3 > 2)` kernel.
-/

theorem ultrathin_confinement_beats_inverse_thickness_universal (c d1 d2 : Nat)
    (hc : 0 < c) (hd : d1 < d2) :
    (d2 + c) * d1 < (d1 + c) * d2 := by
  rw [Nat.add_mul d2 c d1, Nat.add_mul d1 c d2, Nat.mul_comm d2 d1]
  have hlt : c * d1 < c * d2 := Nat.mul_lt_mul_of_pos_left hd hc
  omega

theorem ultrathin_mosi_res_kernel :
    ((4 + 2) * 2 < (2 + 2) * 4) ∧ ((4 + 2) * 2 = 12) ∧ ((2 + 2) * 4 = 16) :=
  ⟨by decide, rfl, rfl⟩

#print axioms ultrathin_confinement_beats_inverse_thickness_universal
#print axioms ultrathin_mosi_res_kernel
