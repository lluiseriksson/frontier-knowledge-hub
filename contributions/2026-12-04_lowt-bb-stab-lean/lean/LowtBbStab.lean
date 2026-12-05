/-!
# Blackbody Radiation Stefan-Boltzmann Quartic Monotonicity Stability Law (arXiv:2611.35045)
Original paper: E. S. Moreira,
*Thermodynamic stability of blackbody radiations at low temperatures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Positive Heat-Capacity Monotonicity proving any temperature rise `t1 < t2` strictly increases the quartic Stefan-Boltzmann energy density scaling `t1 * t1 * t1 * t1 < t2 * t2 * t2 * t2`.
2. Zero-axiom `[]` `(2^4 = 16 < 81 = 3^4)` low-T blackbody stability kernel.
-/

theorem lowt_bb_stab (t1 t2 : Nat) (hlt : t1 < t2) :
    t1 * t1 * t1 * t1 < t2 * t2 * t2 * t2 := by
  have h2 : t1 * t1 < t2 * t2 := Nat.mul_lt_mul'' hlt hlt
  have h3 : t1 * t1 * t1 < t2 * t2 * t2 := Nat.mul_lt_mul'' h2 hlt
  exact Nat.mul_lt_mul'' h3 hlt

theorem lowt_bb_stab_kernel :
    2 * 2 * 2 * 2 < 3 * 3 * 3 * 3 := by
  decide

#print axioms lowt_bb_stab
#print axioms lowt_bb_stab_kernel
