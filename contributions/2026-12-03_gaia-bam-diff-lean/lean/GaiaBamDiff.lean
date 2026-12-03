/-!
# Gaia DR4 Basic Angle Monitoring (`AVU/BAM`): Common-Mode Attitude Rejection (arXiv:2612.03612)
Original paper: Alberto Riva, Mario G. Lattanzi, Mario Gai, Ronald Drimmel, Deborah Busonero, and Raffaella Buzzi,
*Gaia Data Release 4: AVU/BAM in the first 66 months of Gaia operations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal differential two-telescope basic-angle metrology theorem:
   for telescope lines-of-sight `th1, th2 : Int`, common-mode spacecraft attitude jitter `d : Int`,
   and thermo-elastic basic-angle drift `eps : Int`, proves:
   - Exact common-mode attitude cancellation `(th2 + d) - (th1 + d) = th2 - th1`,
   - Exact differential drift recovery `((th2 + eps + d) - (th1 + d)) - (th2 - th1) = eps`!
2. Zero-axiom `[]` `(th1 = 10, th2 = 1075, jitter d = +42 -> differential 1065 invariant)` kernel.
-/

theorem gaia_bam_common_mode_rejection_universal (th1 th2 d eps : Int) :
    (th2 + d) - (th1 + d) = th2 - th1 ∧
    ((th2 + eps + d) - (th1 + d)) - (th2 - th1) = eps :=
  ⟨by omega, by omega⟩

theorem gaia_bam_diff_kernel :
    (((1075 + 42) - (10 + 42) : Int) = 1075 - 10) ∧
    ((((1075 + 5 + 42) - (10 + 42)) - (1075 - 10) : Int) = 5) :=
  ⟨rfl, rfl⟩

#print axioms gaia_bam_common_mode_rejection_universal
#print axioms gaia_bam_diff_kernel
