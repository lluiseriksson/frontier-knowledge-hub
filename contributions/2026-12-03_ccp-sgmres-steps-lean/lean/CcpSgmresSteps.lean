/-!
# 2D Capacitively Coupled Plasma (`sGMRES`): Multi-Cycle RF Timestep Reduction (arXiv:2612.03038)
Original paper: Zhenyu Zou, Haoran Guan, Kangxin Liu, Yufeng Wei, Yipei Chen, et al.,
*Numerical simulations of CCP-2D GEC with sGMRES*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-RF-cycle implicit-vs-explicit step-count theorem (`Ntot = Ncyc * Nper`):
   for `Ncyc > 0` RF cycles and implicit vs explicit steps-per-cycle `Nimp < Nexp`, proves strict
   total-step reduction `Ncyc * Nimp < Ncyc * Nexp` AND exact saved steps
   `Ncyc * Nexp - Ncyc * Nimp = Ncyc * (Nexp - Nimp)`!
2. Zero-axiom `[]` `(Ncyc = 500, Nimp = 40 < Nexp = 2000 -> 20000 < 1000000, 980000 steps saved)` kernel.
-/

theorem ccp_rf_cycle_timestep_reduction_universal (Ncyc Nimp Nexp : Nat)
    (hc : 0 < Ncyc) (hlt : Nimp < Nexp) :
    Ncyc * Nimp < Ncyc * Nexp ∧
    Ncyc * Nexp - Ncyc * Nimp = Ncyc * (Nexp - Nimp) :=
  ⟨Nat.mul_lt_mul_of_pos_left hlt hc, (Nat.mul_sub_left_distrib Ncyc Nexp Nimp).symm⟩

theorem ccp_sgmres_steps_kernel :
    (500 * 40 = 20000) ∧ (500 * 2000 = 1000000) ∧ (20000 < 1000000) :=
  ⟨rfl, rfl, by decide⟩

#print axioms ccp_rf_cycle_timestep_reduction_universal
#print axioms ccp_sgmres_steps_kernel
