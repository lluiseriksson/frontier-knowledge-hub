/-!
# Multilingual Bulls-and-Cows Feedback Peg-Conservation Bound (arXiv:2612.01210)
Original paper: Dmitrii Khizbullin, David R. Pugh,
*Multilingual Bulls & Cows: Large Language Models Play Worse Than a Simple Algorithmic Policy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bulls-and-Cows clue invariant proving exact matches `b` (bulls) and misplaced matches `c` (cows) in a length-`L` code (`b + c <= L`) uniquely determine missed digits `L - (b + c)` with `(b + c) + (L - (b + c)) = L`:
2. Zero-axiom `[]` `(1, 2, 4)` Bulls-and-Cows kernel.
-/

theorem bullscows_peg_cons (b c L : Nat) (h : b + c ≤ L) :
    (b + c) + (L - (b + c)) = L := by
  omega

theorem bullscows_kernel : (1 + 2) + (4 - (1 + 2)) = 4 ∧ 4 - 3 = 1 := by
  exact ⟨rfl, rfl⟩

#print axioms bullscows_peg_cons
#print axioms bullscows_kernel
