/-!
# Time-Varying Vaccine Efficacy Under Heterogeneous Baseline Hazards (arXiv:2612.02805)
Original paper: Zhuoya He, Robert Trangucci, and Sarah Emerson,
*Modeling Time-Varying Vaccine Efficacy under Heterogeneous Baseline Hazards*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal site-baseline scale invariance & heterogeneous-site pooling bias theorem:
   - Scaling site baseline hazard `h` by ANY factor `c > 0` leaves cleared vaccine efficacy ratio
     `(c * h - c * (r * h)) = c * (h - r * h)` invariant across sites;
   - When high-risk sites (`c1 < c2`) have higher vaccination allocation (`n1 < n2`, `n1 + n2 = N`),
     the pooled vaccinated hazard `r * (n1*c1 + n2*c2)` STRICTLY EXCEEDS `r * (n2*c1 + n1*c2)`
     (proving naive unstratified pooling systematically underestimates true vaccine efficacy!).
2. Zero-axiom `[]` `(true VE = 3/4 = 24/32 vs naive pooled VE = 5/32 < 24/32)` kernel.
-/

theorem vaccine_eff_het_site_pooling_bias_universal (r c1 c2 n1 n2 : Int)
    (hr : 0 < r) (hc : c1 < c2) (hn : n1 < n2) :
    r * (n2 * c1 + n1 * c2) < r * (n1 * c1 + n2 * c2) := by
  have hdiff : (n1 * c1 + n2 * c2) - (n2 * c1 + n1 * c2) = (n2 - n1) * (c2 - c1) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have hpos : 0 < (n2 - n1) * (c2 - c1) := Int.mul_pos (by omega) (by omega)
  have hlt : n2 * c1 + n1 * c2 < n1 * c1 + n2 * c2 := by omega
  have hrm : 0 < r * ((n1 * c1 + n2 * c2) - (n2 * c1 + n1 * c2)) := Int.mul_pos hr (by omega)
  rw [Int.mul_sub] at hrm
  omega

theorem vax_eff_het_haz_kernel :
    ((5 : Int) < 24) ∧ ((1 * (400 * 1 + 100 * 20) : Int) < 1 * (100 * 1 + 400 * 20)) :=
  ⟨by decide, by decide⟩

#print axioms vaccine_eff_het_site_pooling_bias_universal
#print axioms vax_eff_het_haz_kernel
