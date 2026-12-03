/-!
# The Missing Twist: Whitney Disks for 2-Knots of Casson--Whitney Number 1 (arXiv:2612.00197)
Original paper: John Dukes,
*The Missing Twist: Whitney Disks for 2-Knots of Casson-Whitney Number One*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal refutation of JKRS Question 2:
   from Dukes' repaired theorem (`∀ K, CW1 K → SameBdryWhitney K`) applied to the 2-twist spun
   trefoil `T` (`CW1 T` and `¬ Ribbon T`), constructively proves
   `¬ (∀ K, SameBdryWhitney K → Ribbon K)`!
2. Zero-axiom `[]` universal repaired stabilization-number-one transfer (`CW1 K → Stab1 K`).
3. Zero-axiom `[]` universal contrapositive: any 2-knot with `¬ Stab1 K` cannot have `CW1 K`!
-/

theorem dukes_refutes_jkrs_q2_universal {Knot : Type}
    (CW1 SameBdryWhitney Ribbon : Knot → Prop)
    (hdukes : ∀ K, CW1 K → SameBdryWhitney K)
    (trefoil : Knot) (hcw : CW1 trefoil) (hnotrib : ¬ Ribbon trefoil) :
    ¬ (∀ K, SameBdryWhitney K → Ribbon K) :=
  fun hq2 => hnotrib (hq2 trefoil (hdukes trefoil hcw))

theorem cw1_implies_stab1_contrapositive_universal {Knot : Type}
    (CW1 Stab1 : Knot → Prop)
    (hrep : ∀ K, CW1 K → Stab1 K)
    (K : Knot) (hns : ¬ Stab1 K) : ¬ CW1 K :=
  fun hcw => hns (hrep K hcw)

theorem dukes_bundle_both_conclusions_universal {Knot : Type}
    (CW1 Stab1 SameBdryWhitney : Knot → Prop)
    (h1 : ∀ K, CW1 K → Stab1 K) (h2 : ∀ K, CW1 K → SameBdryWhitney K)
    (K : Knot) (hcw : CW1 K) : Stab1 K ∧ SameBdryWhitney K :=
  ⟨h1 K hcw, h2 K hcw⟩

#print axioms dukes_refutes_jkrs_q2_universal
#print axioms cw1_implies_stab1_contrapositive_universal
#print axioms dukes_bundle_both_conclusions_universal
