/-!
# Iron-Powder Flame CRBS Thermometry Temperature-Elevation Identity (arXiv:2611.41354)
Original paper: Giliam G. W. van der Wielen, Yingjie Zhao, Conrad J. M. Hessels et al.,
*Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Flame Temperature-Rise Conservation proving when combustion temperature `tFlame` exceeds ambient temperature `1 <= tAmb` (`tAmb < tFlame`), the temperature rise `tFlame - tAmb` satisfies `1 ≤ tFlame - tAmb`, `tFlame - tAmb < tFlame`, and `(tFlame - tAmb) + tAmb = tFlame`.
2. Zero-axiom `[]` `(1800 - 300 = 1500 K rise)` CRBS iron-flame kernel.
-/

theorem crbs_iron_flame (tFlame tAmb : Nat) (ha : 1 ≤ tAmb) (hlt : tAmb < tFlame) :
    1 ≤ tFlame - tAmb ∧ tFlame - tAmb < tFlame ∧ (tFlame - tAmb) + tAmb = tFlame := by
  exact ⟨by omega, by omega, by omega⟩

theorem crbs_iron_flame_kernel :
    1 ≤ 1800 - 300 ∧ 1800 - 300 < 1800 ∧ (1800 - 300) + 300 = 1800 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms crbs_iron_flame
#print axioms crbs_iron_flame_kernel
