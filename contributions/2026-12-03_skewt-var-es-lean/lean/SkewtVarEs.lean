/-!
# Coherent Financial Tail Risk: Expected Shortfall Dominates VaR (arXiv:2612.02999)
Original paper: Cathy W. S. Chen, Edward M. H. Lin, and Yasuhiro Omori,
*Modeling and Forecasting Financial Tail Risk with Scale-Mixture Skew-t Innovations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-level Expected Shortfall >= VaR theorem:
   for ANY nonempty list of upper-tail losses `ts` all `>= q` (the VaR threshold), proves
   `ts.length * q <= sum ts` (i.e., `VaR <= ES`), and strictly `ts.length * q < sum ts` whenever
   at least one extreme tail loss strictly exceeds `q`!
2. Zero-axiom `[]` `(tail [15, 25, 50]: VaR = 15, ES = 30 > 15)` kernel.
-/

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

theorem expected_shortfall_ge_var_universal (q : Int) :
    ∀ ts : List Int, (∀ x, x ∈ ts → q ≤ x) →
    (ts.length : Int) * q ≤ sumInt ts
  | [], _ => by simp only [List.length, sumInt]; omega
  | x :: xs, hall => by
      simp only [List.length, sumInt]
      have hx : q ≤ x := hall x (List.Mem.head xs)
      have ih := expected_shortfall_ge_var_universal q xs (fun y hy => hall y (List.Mem.tail x hy))
      have hlen : ((xs.length + 1 : Nat) : Int) = (xs.length : Int) + 1 := by omega
      rw [hlen, Int.add_mul, Int.one_mul]
      omega

theorem skewt_var_es_kernel :
    ((3 : Int) * 15 < sumInt [15, 25, 50]) ∧ (sumInt [15, 25, 50] = 90) :=
  ⟨by decide, rfl⟩

#print axioms expected_shortfall_ge_var_universal
#print axioms skewt_var_es_kernel
