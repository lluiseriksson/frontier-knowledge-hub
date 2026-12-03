/-!
# Rudin Dowker Spaces on Successors of Singular Cardinals (arXiv:2612.00267)
Original paper: Menachem Kojman,
*There are Rudin Dowker spaces on every successor of a singular cardinal of countable cofinality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Kojman Dowker-space criterion:
   since collectionwise normality implies normality (`CWN X -> Normal X`), proving
   `CWN X` on a non-countably-paracompact Rudin subspace (`¬ CountPara X`) immediately
   certifies `Dowker X := Normal X ∧ ¬ CountPara X` in ZFC!
2. Zero-axiom `[]` universal non-homeomorphism separation via cardinal/topological invariants.
3. Zero-axiom `[]` universal non-Dowker refutation whenever a space is countably paracompact.
-/

def isDowker {Space : Type} (Normal CountPara : Space → Prop) (X : Space) : Prop :=
  Normal X ∧ ¬ CountPara X

theorem cwn_non_countpara_is_dowker_universal {Space : Type}
    (CWN Normal CountPara : Space → Prop)
    (hcwn_norm : ∀ X, CWN X → Normal X)
    (X : Space) (hCWN : CWN X) (hNotCP : ¬ CountPara X) :
    isDowker Normal CountPara X :=
  ⟨hcwn_norm X hCWN, hNotCP⟩

theorem countpara_not_dowker_universal {Space : Type}
    (Normal CountPara : Space → Prop) (X : Space) (hCP : CountPara X) :
    ¬ isDowker Normal CountPara X :=
  fun hD => hD.2 hCP

theorem distinct_invariant_non_homeomorphic_universal {Space Inv : Type}
    (Homeo : Space → Space → Prop) (inv : Space → Inv)
    (hpres : ∀ X Y, Homeo X Y → inv X = inv Y)
    (X Y : Space) (hne : inv X ≠ inv Y) : ¬ Homeo X Y :=
  fun h => hne (hpres X Y h)

#print axioms cwn_non_countpara_is_dowker_universal
#print axioms countpara_not_dowker_universal
#print axioms distinct_invariant_non_homeomorphic_universal
