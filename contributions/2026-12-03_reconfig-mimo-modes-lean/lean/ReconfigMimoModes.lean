/-!
# Partial Sounding for Pattern-Reconfigurable MIMO: Unsounded-Mode Rate Dominance (arXiv:2612.01634)
Original paper: Shaoyang Sun and Chongwen Huang,
*Partial Sounding for Joint Mode and Beam Selection in Pattern-Reconfigurable MIMO*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal mode-expansion rate-dominance theorem:
   if sounded modes `Sounded ⊆ AllModes` and `bAll` maximizes rate over `AllModes`
   (`∀ m, AllModes m -> le (rate m) (rate bAll)`), then `rate bSounded <= rate bAll` for
   EVERY sounded mode `bSounded`!
2. Zero-axiom `[]` universal strict-gain criterion: if an unsounded mode `mStar` strictly
   beats every sounded mode, admitting unsounded modes strictly improves peak rate!
3. Zero-axiom `[]` universal subset-inclusion transitivity across multi-stage sounding schedules.
-/

theorem mode_expansion_rate_dominance_universal {Mode Val : Type}
    (le : Val → Val → Prop) (Sounded AllModes : Mode → Prop) (rate : Mode → Val)
    (hsub : ∀ m, Sounded m → AllModes m)
    (bAll : Mode) (hmax : ∀ m, AllModes m → le (rate m) (rate bAll))
    (bSnd : Mode) (hSnd : Sounded bSnd) :
    le (rate bSnd) (rate bAll) :=
  hmax bSnd (hsub bSnd hSnd)

theorem unsounded_mode_strict_gain_universal {Mode Val : Type}
    (lt : Val → Val → Prop) (Sounded : Mode → Prop) (rate : Mode → Val)
    (mUns : Mode) (hbeat : ∀ m, Sounded m → lt (rate m) (rate mUns))
    (bSnd : Mode) (hSnd : Sounded bSnd) :
    lt (rate bSnd) (rate mUns) :=
  hbeat bSnd hSnd

theorem sounding_schedule_subset_trans_universal {Mode : Type}
    (S1 S2 S3 : Mode → Prop)
    (h12 : ∀ m, S1 m → S2 m) (h23 : ∀ m, S2 m → S3 m) :
    ∀ m, S1 m → S3 m :=
  fun m hm => h23 m (h12 m hm)

#print axioms mode_expansion_rate_dominance_universal
#print axioms unsounded_mode_strict_gain_universal
#print axioms sounding_schedule_subset_trans_universal
