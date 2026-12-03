/-!
# Self-Bound Quark-Star Equation of State: Surface Density & Subluminal Causality (arXiv:2612.04193)
Original paper: Anirudh S. Nemmani, J. Leszek Zdunik, and Michał Bejger,
*Gravitational-wave reconstruction of quark-matter equation of state*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear self-bound quark-matter EOS (`p = (cs_num / cs_den) * (rho - rho_s)`) theorem:
   for causal sound speed `0 < a < D` (`c_s^2 = a/D < 1`) and interior densities `rho_s < rho1 < rho2`,
   proves:
   - Vanishing surface pressure `a * (rho_s - rho_s) = 0`,
   - Strict monotonicity `a * (rho1 - rho_s) < a * (rho2 - rho_s)`,
   - Strict subluminal causality `a * (rho2 - rho1) < D * (rho2 - rho1)` (`dp / drho < 1` everywhere!).
2. Zero-axiom `[]` `(MIT bag a=1, D=3, rho_s=4: p(4)=0, p(7)=1, dp/drho = 1/3 < 1)` kernel.
-/

theorem quark_star_linear_eos_causal_mono_universal (a D rhoS rho1 rho2 : Int)
    (ha : 0 < a) (hcaus : a < D) (h1 : rhoS < rho1) (h12 : rho1 < rho2) :
    a * (rhoS - rhoS) = 0 ∧
    0 < a * (rho1 - rhoS) ∧
    a * (rho1 - rhoS) < a * (rho2 - rhoS) ∧
    a * (rho2 - rho1) < D * (rho2 - rho1) := by
  have hz : a * (rhoS - rhoS) = 0 := by
    have h0 : rhoS - rhoS = 0 := by omega
    rw [h0, Int.mul_zero]
  have hp1 : 0 < a * (rho1 - rhoS) := Int.mul_pos ha (by omega)
  have hdiff : a * (rho2 - rhoS) - a * (rho1 - rhoS) = a * (rho2 - rho1) := by
    rw [← Int.mul_sub a (rho2 - rhoS) (rho1 - rhoS)]
    have hs : (rho2 - rhoS) - (rho1 - rhoS) = rho2 - rho1 := by omega
    rw [hs]
  have hp2 : 0 < a * (rho2 - rho1) := Int.mul_pos ha (by omega)
  have hsub : 0 < (D - a) * (rho2 - rho1) := Int.mul_pos (by omega) (by omega)
  rw [Int.sub_mul] at hsub
  exact ⟨hz, hp1, by omega, by omega⟩

theorem quark_eos_gw_kernel :
    ((1 * (4 - 4) : Int) = 0) ∧ ((1 * (7 - 4) : Int) < 3 * (7 - 4)) :=
  ⟨rfl, by decide⟩

#print axioms quark_star_linear_eos_causal_mono_universal
#print axioms quark_eos_gw_kernel
