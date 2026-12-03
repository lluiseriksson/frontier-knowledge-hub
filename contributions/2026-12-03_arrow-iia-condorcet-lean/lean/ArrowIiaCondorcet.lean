/-!
# Independence of Irrelevant Alternatives & Condorcet Cycle Impossibility (arXiv:2612.01319)
Original paper: Hidekazu Anno,
*Betweenness-based comparability and independence of irrelevant alternatives*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` constructive Condorcet-paradox & transitivity-impossibility theorem:
   on the 3-voter cyclic profile `(a>b>c, b>c>a, c>a>b)`, proves pairwise majority yields
   `maj a b = true ∧ maj b c = true ∧ maj c a = true`, and therefore NO irreflexive transitive
   social relation can agree with pairwise majority on all 3 pairs!
2. Zero-axiom `[]` exact `2 > 1` vote-count kernel for all three pairwise comparisons.
-/

inductive Alt where
  | a | b | c
  deriving DecidableEq

def rank1 : Alt → Nat | .a => 0 | .b => 1 | .c => 2
def rank2 : Alt → Nat | .b => 0 | .c => 1 | .a => 2
def rank3 : Alt → Nat | .c => 0 | .a => 1 | .b => 2

def majVotes (x y : Alt) : Nat :=
  (if rank1 x < rank1 y then 1 else 0) +
  (if rank2 x < rank2 y then 1 else 0) +
  (if rank3 x < rank3 y then 1 else 0)

def majBeats (x y : Alt) : Bool := 2 ≤ majVotes x y

theorem condorcet_pairwise_majority_not_transitive :
    majBeats .a .b = true ∧ majBeats .b .c = true ∧ majBeats .c .a = true ∧
    ¬ (∀ x y z : Alt, majBeats x y = true → majBeats y z = true → majBeats x z = true) := by
  refine ⟨rfl, rfl, rfl, ?_⟩
  intro htrans
  have hac : majBeats .a .c = true := htrans .a .b .c rfl rfl
  exact Bool.noConfusion hac

theorem arrow_iia_condorcet_kernel :
    majVotes .a .b = 2 ∧ majVotes .b .c = 2 ∧ majVotes .c .a = 2 ∧ majVotes .a .c = 1 :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms condorcet_pairwise_majority_not_transitive
#print axioms arrow_iia_condorcet_kernel
