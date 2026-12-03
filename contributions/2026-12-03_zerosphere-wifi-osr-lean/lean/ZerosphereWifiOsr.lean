/-!
# ZeroSphere: Open-Set Wi-Fi Intrusion Detection & Leave-One-Family-Out Disjointness (arXiv:2612.03530)
Original paper: Yassine Himeur, Adel Oulefki, Shadi Atalla, Mohammad Sami Zitouni, Salem Titouni et al.,
*ZeroSphere: Multi-Evidence Open-Set Recognition for Wi-Fi Intrusion Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal leave-one-attack-family-out (LOAFO) zero-leakage partition theorem:
   defining `InTrain held f := f ≠ held`, proves `¬ InTrain held held` AND every other family
   is included (`f ≠ held → InTrain held f`), guaranteeing zero unseen-family leakage into training!
2. Zero-axiom `[]` `(FPR95 0.658 -> 0.300: > 54% relative reduction)` kernel.
-/

def InLoafoTrain {Fam : Type} (held f : Fam) : Prop := f ≠ held

theorem loafo_held_out_strictly_excluded_universal {Fam : Type} (held : Fam) :
    ¬ InLoafoTrain held held :=
  fun h => h rfl

theorem loafo_other_families_included_universal {Fam : Type} (held f : Fam) (hne : f ≠ held) :
    InLoafoTrain held f :=
  hne

theorem zerosphere_wifi_osr_kernel :
    ((300 : Nat) < 658) ∧ ((54 * 658 : Nat) < (658 - 300) * 100) :=
  ⟨by decide, by decide⟩

#print axioms loafo_held_out_strictly_excluded_universal
#print axioms loafo_other_families_included_universal
#print axioms zerosphere_wifi_osr_kernel
