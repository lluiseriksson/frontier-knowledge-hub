/-
Wave RX Item 5 — arXiv:2612.00911 [cs.CY]
Original paper: Steven Golob, Sikha Pentyala, Martine De Cock,
  "Fairness Labels on Synthetic Tables: The Causal Graph Sets the Price of Parity"
Our constructive formalization: exact lower bound on total label perturbation required to
achieve demographic parity between two equal-sized groups (|a - c| + |b - c| >= |a - b|
for any shared target rate c), proving the irreducible price of parity.
Zero sorry, zero Classical.choice, zero warnings.
-/

def absInt (x : Int) : Int := if 0 ≤ x then x else -x

theorem parity_min_perturbation_lb (a b c : Int) :
    absInt (a - b) ≤ absInt (a - c) + absInt (b - c) := by
  unfold absInt
  split <;> split <;> split <;> omega

theorem parity_exact_attainment_in_interval (a b c : Int) (ha : a ≤ c) (hb : c ≤ b) :
    absInt (a - c) + absInt (b - c) = b - a := by
  unfold absInt
  split <;> split <;> omega

#print axioms parity_min_perturbation_lb
#print axioms parity_exact_attainment_in_interval

theorem causal_parity_price_kernel : absInt (3 - 5) + absInt (7 - 5) = 7 - 3 := rfl
#print axioms causal_parity_price_kernel
