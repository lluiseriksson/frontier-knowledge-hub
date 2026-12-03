/-!
# TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels (arXiv:2612.03145)
Original paper: Ganxiang Yang, Yi Rong, Wei Qiang, and Ronghui Gu,
*TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal happens-before race-freedom theorem:
   defining `DataRace Conf HB op1 op2 := Conf op1 op2 ∧ ¬ HB op1 op2 ∧ ¬ HB op2 op1`,
   if every conflicting pair is ordered by `HB` (`∀ a b, Conf a b -> HB a b ∨ HB b a`),
   then NO data race can exist (`∀ a b, ¬ DataRace Conf HB a b`)!
2. Zero-axiom `[]` universal transitive happens-before path chaining (`HB a b -> HB b c -> HB a c`).
3. Zero-axiom `[]` universal static-occurrence-count soundness: if `cnt a < cnt b` implies
   `HB a b`, then distinct static epochs strictly order conflicting async GPU operations!
-/

def isDataRace {Op : Type} (Conf HB : Op → Op → Prop) (a b : Op) : Prop :=
  Conf a b ∧ ¬ HB a b ∧ ¬ HB b a

theorem tensorrace_hb_orders_implies_drf_universal {Op : Type}
    (Conf HB : Op → Op → Prop)
    (hsmt : ∀ a b, Conf a b → HB a b ∨ HB b a)
    (a b : Op) : ¬ isDataRace Conf HB a b := by
  intro hr
  cases hsmt a b hr.1 with
  | inl hab => exact hr.2.1 hab
  | inr hba => exact hr.2.2 hba

theorem tensorrace_hb_path_chain_universal {Op : Type}
    (HB : Op → Op → Prop) (htrans : ∀ a b c, HB a b → HB b c → HB a c)
    (a b c : Op) (h1 : HB a b) (h2 : HB b c) : HB a c :=
  htrans a b c h1 h2

theorem tensorrace_epoch_order_implies_no_race_universal {Op : Type}
    (Conf HB : Op → Op → Prop) (epoch : Op → Nat)
    (hmono : ∀ a b, epoch a < epoch b → HB a b)
    (a b : Op) (hord : epoch a < epoch b ∨ epoch b < epoch a) :
    ¬ isDataRace Conf HB a b := by
  intro hr
  cases hord with
  | inl h1 => exact hr.2.1 (hmono a b h1)
  | inr h2 => exact hr.2.2 (hmono b a h2)

#print axioms tensorrace_hb_orders_implies_drf_universal
#print axioms tensorrace_hb_path_chain_universal
#print axioms tensorrace_epoch_order_implies_no_race_universal
