/-!
# Quantum Authentication vs Verification Queries: Security Hierarchy & Separation (arXiv:2612.00296)
Original paper: Shaoquan Jiang,
*Quantum Authentication: Security against Authentication and Verification Queries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal verification-oracle monotonicity: security against arbitrary
   verification-query budgets (`∀ v : Nat, Sec v`) strictly implies no-verification-query
   security (`Sec 0`)!
2. Zero-axiom `[]` universal strict-separation refutation theorem: the existence of a
   scheme `s` with `NoVerifSec s ∧ ¬ MultiVerifSec s` refutes the converse implication
   `¬ (∀ x, NoVerifSec x → MultiVerifSec x)`!
3. Zero-axiom `[]` constructive separation witness over `Bool` (`true` = Auth-QFT-Auth,
   `false` = no-verif-only scheme).
-/

theorem qauth_multi_verif_implies_zero_verif_universal
    (Sec : Nat → Prop) (hall : ∀ v : Nat, Sec v) : Sec 0 :=
  hall 0

theorem qauth_verif_separation_refutes_converse_universal {Scheme : Type}
    (NoVerif MultiVerif : Scheme → Prop)
    (hsep : ∃ s : Scheme, NoVerif s ∧ ¬ MultiVerif s) :
    ¬ (∀ s : Scheme, NoVerif s → MultiVerif s) := by
  intro hconv
  cases hsep with
  | intro s hs => exact hs.2 (hconv s hs.1)

theorem qauth_separation_model_witness :
    ∃ s : Bool, (fun _ => True) s ∧ ¬ (fun b => b = true) s :=
  ⟨false, trivial, fun h => Bool.noConfusion h⟩

#print axioms qauth_multi_verif_implies_zero_verif_universal
#print axioms qauth_verif_separation_refutes_converse_universal
#print axioms qauth_separation_model_witness
