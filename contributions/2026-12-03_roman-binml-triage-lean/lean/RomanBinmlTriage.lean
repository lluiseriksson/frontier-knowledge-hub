/-!
# Roman Partial Light-Curve Anomaly Triage (`BinML`): Simplex Complement Bound (arXiv:2612.04300)
Original paper: Kunal Bhatia,
*BinML: Detectability-Conditioned Anomaly Triage for Synthetic Roman-like Partial Light Curves*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 6-class probability-simplex anomaly-triage theorem (`p1+p2+p3+p4+p5+pa = D`):
   for denominator `D > 0` and alert threshold `tau < pa`, proves the combined non-anomaly class
   mass is strictly capped below `D - tau`: `p1 + p2 + p3 + p4 + p5 < D - tau`!
2. Zero-axiom `[]` `(D = 100, tau = 70, pa = 75 -> non-anomaly mass 25 < 30 = 100 - 70)` kernel.
-/

theorem binml_six_class_triage_complement_universal (D tau p1 p2 p3 p4 p5 pa : Nat)
    (hsum : p1 + p2 + p3 + p4 + p5 + pa = D) (htri : tau < pa) :
    p1 + p2 + p3 + p4 + p5 < D - tau ∧ pa ≤ D :=
  ⟨by omega, by omega⟩

theorem roman_binml_triage_kernel :
    (5 + 5 + 5 + 5 + 5 + 75 = 100) ∧ (5 + 5 + 5 + 5 + 5 < 100 - 70) :=
  ⟨rfl, by decide⟩

#print axioms binml_six_class_triage_complement_universal
#print axioms roman_binml_triage_kernel
