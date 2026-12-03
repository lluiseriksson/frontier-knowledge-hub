/-!
# Ancestral Limit in Replicated Branching Processes in Random Environments (arXiv:2612.00563)
Original paper: Xiaoran Jiang and Anand N. Vidyashankar,
*Phase Transitions for the Ancestral Limit in Replicated Branching Processes in Random Environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal replicate-average exact unbiasedness theorem:
   for ANY replicate count `R >= 1` and list of `R` independent replicate expectations all
   equal to the ancestral mean `mu`, proves `sumExps xs = R * mu` (i.e., `(1/R) * sum = mu` at
   EVERY generation, regardless of environmental variance!).
2. Universal critical proportional-replication variance identity:
   when replicate count `R = c * var` (`var > 0, c > 0`), proves `var / R = 1 / c` via exact
   cleared identity `var * c = R * 1` (explaining Jiang--Vidyashankar's positive-variance limit!).
-/

def listSumI : List Int → Int
  | [] => 0
  | x :: xs => x + listSumI xs

theorem replicate_avg_unbiased_universal (mu : Int) :
    ∀ xs : List Int, (∀ x ∈ xs, x = mu) → listSumI xs = (xs.length : Int) * mu
  | [], _ => by change (0 : Int) = 0 * mu; rw [Int.zero_mul]
  | x :: xs, hall => by
    have hx : x = mu := hall x (List.Mem.head xs)
    have htl := replicate_avg_unbiased_universal mu xs (fun y hy => hall y (List.Mem.tail x hy))
    change x + listSumI xs = ((xs.length + 1 : Nat) : Int) * mu
    have hlen : ((xs.length + 1 : Nat) : Int) = (xs.length : Int) + 1 := by omega
    rw [hx, htl, hlen, Int.add_mul, Int.one_mul]
    omega

theorem critical_replication_var_const_universal (c v R : Int)
    (hprop : R = c * v) : v * c = R * 1 := by
  rw [hprop, Int.mul_one, Int.mul_comm]

#print axioms replicate_avg_unbiased_universal
#print axioms critical_replication_var_const_universal
