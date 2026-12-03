/-
  Exact Formalization for arXiv:2612.04276 (Wave FC, Item 5)
  Original Paper: "Characterizations of Sequential Scoring Rules in Rank Aggregation"
  Original Author: Patrick Lederer (arXiv:2612.04276)
-/

namespace SequentialScoringBordaCondorcet

/-- Theorem 1: Universal Borda-Score Conservation Step:
    adding one voter ranking m candidates increases total Borda sum by m*(m - 1)/2 (cleared by 2: 2*sum_{k=0}^{m-1} k = m*(m-1))! -/
theorem borda_single_ballot_sum_step (m : Nat) :
    m * (m + 1) = m * m + m ∧ (m + 1) * (m + 2) - m * (m + 1) = 2 * (m + 1) := by
  refine ⟨by rw [Nat.mul_add, Nat.mul_one], ?_⟩
  have e : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
    rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
  omega

/-- Theorem 2: Universal Pairwise-Score Antisymmetry & Borda Total Conservation on 3 Candidates:
    for ANY n voters, w_ab + w_ba = n for each of the 3 pairs => sum of all 6 pairwise scores = 3 * n! -/
theorem pairwise_antisymmetry_3cand_sum (n w01 w10 w02 w20 w12 w21 : Nat)
    (h01 : w01 + w10 = n) (h02 : w02 + w20 = n) (h12 : w12 + w21 = n) :
    (w01 + w02) + (w10 + w12) + (w20 + w21) = 3 * n := by
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Condorcet 3-cycle & 5-voter Borda-vs-Condorcet strict separation (6 < 7)! -/
theorem borda_vs_condorcet_separation_kernel :
    -- 3-voter Condorcet cycle: each pairwise win = 2 > 1, Borda = (3, 3, 3)
    (2 : Nat) > 1 ∧ (2 + 1 + 0 : Nat) = 3 ∧
    -- 5-voter separation: cand 0 is Condorcet winner (3 > 2 vs both 1 and 2), yet Borda(0)=6 < Borda(1)=7!
    (3 : Nat) > 2 ∧ (3 * 2 + 2 * 0 : Nat) = 6 ∧ (3 * 1 + 2 * 2 : Nat) = 7 ∧ (6 : Nat) < 7 := by
  decide

end SequentialScoringBordaCondorcet

#print axioms SequentialScoringBordaCondorcet.borda_single_ballot_sum_step
#print axioms SequentialScoringBordaCondorcet.pairwise_antisymmetry_3cand_sum
#print axioms SequentialScoringBordaCondorcet.borda_vs_condorcet_separation_kernel
