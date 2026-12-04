/-!
# Agentic DBMS Bottleneck-First Tuning Amdahl Dominance (arXiv:2612.01313)
Original paper: Xinyue Yang, Chaozheng Wang, Chen Zheng, Heng Zhang, Yanjun Wu,
*Diagnose Before You Tune: Agentic Bottleneck Diagnosis for Database Tuning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bottleneck-priority equivalence proving halving the diagnosed dominant component beats halving the non-bottleneck component (`tBot + 2*tOther < 2*tBot + tOther`) IFF `tOther < tBot`:
2. Zero-axiom `[]` DBMS bottleneck-diagnosis kernel.
-/

theorem dbms_bottleneck_tuning_iff (tBot tOther : Nat) :
    tBot + 2 * tOther < 2 * tBot + tOther ↔ tOther < tBot := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem dbms_diag_kernel : 80 + 2 * 20 < 2 * 80 + 20 := by
  decide

#print axioms dbms_bottleneck_tuning_iff
#print axioms dbms_diag_kernel
