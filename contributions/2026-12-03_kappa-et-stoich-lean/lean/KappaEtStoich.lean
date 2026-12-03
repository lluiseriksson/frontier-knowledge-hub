/-!
# Organic Superconductor `κ-(ET)₄Hg_{3-δ}X₈`: Exact Charge-Neutrality Hole-Doping Law (arXiv:2612.03063)
Original paper: Dita Puspita Sari, Arifa D. Agustin, Aulia A. Firdaus, Tsukasa Takahashi, Ishana Tupe, et al.,
*Crystal Structure and Molecular Charge of Two Crystal Morphologies of `κ-(ET)₄Hg_{3-δ}X₈` (X = Cl, Br)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal charge-neutrality stoichiometry theorem (`4 * q_ET + 2 * (3 - δ) = 8`, scaled by `D > 0`):
   for Hg vacancy deficit `delta = d / D`, proves exact total ET charge `8 * D - 2 * (3 * D - d) = 2 * D + 2 * d`
   AND strict hole doping above quarter-filling (`2 * D < 2 * D + 2 * d ↔ 0 < d`)!
2. Zero-axiom `[]` `(D = 100, d = 11 (δ = 0.11) -> 4*q_ET = 2.22 -> q_ET = +0.555 > +0.5)` kernel.
-/

theorem kappa_et_hg_charge_doping_universal (D d : Nat) (hcap : d ≤ 3 * D) :
    8 * D - 2 * (3 * D - d) = 2 * D + 2 * d ∧
    (2 * D < 2 * D + 2 * d ↔ 0 < d) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem kappa_et_stoich_kernel :
    (8 * 100 - 2 * (3 * 100 - 11) = 222) ∧ (200 < 222) :=
  ⟨rfl, by decide⟩

#print axioms kappa_et_hg_charge_doping_universal
#print axioms kappa_et_stoich_kernel
