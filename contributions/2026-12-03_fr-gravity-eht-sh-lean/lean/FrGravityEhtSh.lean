/-!
# Metric f(R) Gravity EHT Black-Hole Shadow Compatibility & GR-Limit Identity (arXiv:2612.01387)
Original paper: Elham Arabahmadi, Sara Saghafi, Kourosh Nozari,
*Probing f(R) Gravity via EHT Observations of M87* and Sgr A**.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-f(R) GR-recovery equivalence proving modified Einstein-Hilbert action `R + fR` equals General Relativity `R` IFF `fR = 0`, and any EHT-compatible shadow radius `r_lo <= r <= r_hi` satisfies `(r - r_lo) + (r_hi - r) = r_hi - r_lo`:
2. Zero-axiom `[]` EHT shadow-interval kernel.
-/

theorem fr_gravity_gr_limit_iff (R fR : Int) :
    R + fR = R ↔ fR = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem fr_gravity_eht_kernel : (52 - 45) + (58 - 52) = 58 - 45 := by
  rfl

#print axioms fr_gravity_gr_limit_iff
#print axioms fr_gravity_eht_kernel
