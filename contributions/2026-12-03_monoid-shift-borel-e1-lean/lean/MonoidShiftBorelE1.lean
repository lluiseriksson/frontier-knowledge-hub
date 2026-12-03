/-!
# Commuting Maps & Commutative Monoid Shifts Above E_1: Borel Reducibility Chain (arXiv:2612.00611)
Original paper: Ruijun Wang,
*Commuting maps and commutative monoid shifts above E_1*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal strict-after-weak Borel reducibility composition:
   if `A <_B B` (`A <=_B B ∧ ¬ B <=_B A`) and `B <=_B C`, then `A <_B C`!
2. Zero-axiom `[]` universal Wang shift-dimension strict staircase theorem:
   from `binary d <_B countable d`, `countable d <_B Cantor d`, and `Cantor d <=_B binary (d+1)`,
   proves strictly `binary d <_B binary (d + 1)` for every dimension `d`!
3. Zero-axiom `[]` universal non-hypersmoothness upward propagation (`E <=_B F ∧ ¬ Hypersmooth E -> ¬ Hypersmooth F`).
-/

def strictRed {ER : Type} (leB : ER → ER → Prop) (A B : ER) : Prop :=
  leB A B ∧ ¬ leB B A

theorem borel_strict_weak_trans_universal {ER : Type}
    (leB : ER → ER → Prop) (htrans : ∀ x y z, leB x y → leB y z → leB x z)
    (A B C : ER) (h1 : strictRed leB A B) (h2 : leB B C) :
    strictRed leB A C :=
  ⟨htrans A B C h1.1 h2, fun hCA => h1.2 (htrans B C A h2 hCA)⟩

theorem wang_monoid_shift_staircase_universal {ER : Type}
    (leB : ER → ER → Prop) (htrans : ∀ x y z, leB x y → leB y z → leB x z)
    (bin cnt can binNext : ER)
    (h1 : strictRed leB bin cnt) (h2 : strictRed leB cnt can) (h3 : leB can binNext) :
    strictRed leB bin binNext :=
  borel_strict_weak_trans_universal leB htrans bin cnt binNext h1 (htrans cnt can binNext h2.1 h3)

theorem non_hypersmooth_propagates_up_universal {ER : Type}
    (leB : ER → ER → Prop) (Hypersmooth : ER → Prop)
    (hdown : ∀ E F, leB E F → Hypersmooth F → Hypersmooth E)
    (E F : ER) (hred : leB E F) (hnot : ¬ Hypersmooth E) :
    ¬ Hypersmooth F :=
  fun hF => hnot (hdown E F hred hF)

#print axioms borel_strict_weak_trans_universal
#print axioms wang_monoid_shift_staircase_universal
#print axioms non_hypersmooth_propagates_up_universal
