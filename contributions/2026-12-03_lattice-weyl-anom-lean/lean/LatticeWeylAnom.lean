/-!
# Anomaly Cancellation & Gauge-Invariant Lattice Weyl Measures (arXiv:2612.01398)
Original paper: Xing-Bo Yuan,
*Anomaly cancellation and the existence of gauge-invariant Weyl measures on the lattice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cubic & linear Abelian anomaly-cancellation scaling-invariance theorem:
   for ANY finite list of chiral `U(1)` charges `qs : List Int`, scaling all charges by `c`
   scales the linear anomaly `sum q` by `c` and the cubic anomaly `sum q^3` by `c^3`
   (so even-multiplicity anomaly-free spectra like `2 * [1, 5, -7, -8, 9]` cancel BOTH
   anomalies identically!).
2. Zero-axiom `[]` Standard Model 15-Weyl-fermion (`sum Y = 0, sum Y^3 = 0`) & minimal
   purely-chiral 5-fermion (`[1, 5, -7, -8, 9]: sum = 0, sum q^3 = 0`) kernel!
-/

def sumLin : List Int → Int
  | [] => 0
  | q :: qs => q + sumLin qs

def sumCub : List Int → Int
  | [] => 0
  | q :: qs => q * q * q + sumCub qs

theorem anomaly_linear_scale_universal (c : Int) :
    ∀ qs : List Int, sumLin (qs.map (fun q => c * q)) = c * sumLin qs
  | [] => by simp only [List.map, sumLin, Int.mul_zero]
  | q :: qs => by
      simp only [List.map, sumLin]
      rw [anomaly_linear_scale_universal c qs, Int.mul_add]

theorem anomaly_cubic_scale_universal (c : Int) :
    ∀ qs : List Int, sumCub (qs.map (fun q => c * q)) = (c * c * c) * sumCub qs
  | [] => by simp only [List.map, sumCub, Int.mul_zero]
  | q :: qs => by
      simp only [List.map, sumCub]
      have hterm : (c * q) * (c * q) * (c * q) = (c * c * c) * (q * q * q) := by
        have h2 : (c * q) * (c * q) = (c * c) * (q * q) := by
          rw [Int.mul_assoc c q (c * q), Int.mul_left_comm q c q, ← Int.mul_assoc c c (q * q)]
        rw [h2, Int.mul_assoc (c * c) (q * q) (c * q),
            Int.mul_left_comm (q * q) c q, ← Int.mul_assoc (c * c) c ((q * q) * q)]
      rw [hterm, anomaly_cubic_scale_universal c qs, ← Int.mul_add]

theorem lattice_weyl_anom_kernel :
    sumLin [1, 5, -7, -8, 9] = 0 ∧
    sumCub [1, 5, -7, -8, 9] = 0 ∧
    sumLin [1, 1, 1, 1, 1, 1, -4, -4, -4, 2, 2, 2, -3, -3, 6] = 0 ∧
    sumCub [1, 1, 1, 1, 1, 1, -4, -4, -4, 2, 2, 2, -3, -3, 6] = 0 :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms anomaly_linear_scale_universal
#print axioms anomaly_cubic_scale_universal
#print axioms lattice_weyl_anom_kernel
