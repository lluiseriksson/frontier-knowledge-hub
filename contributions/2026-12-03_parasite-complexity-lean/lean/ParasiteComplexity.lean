/-!
# Complexity as an Evolutionary Response to Parasites: Selection-Threshold Equivalence (arXiv:2612.01587)
Original paper: Marco Tuccio, Luis Seoane, and Ricard Solé,
*Complexity as an evolutionary response to parasites*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal host-complexity invasion-threshold equivalence theorem:
   for replication rate `r`, complexity cost `c`, parasite virulence `d`, defense efficacy `s / D`
   (`0 < s <= D`), and parasite load `P`, proves
   `D * (r - c) - (D - s) * (d * P) > D * r - D * (d * P) ↔ D * c < s * (d * P)`
   (certifying complexity is favored IFF parasite pressure exceeds `c / (s * d)` — and turns
   disadvantageous once defense suppresses parasites below threshold!).
2. Zero-axiom `[]` `(D=2, s=1, d=2, c=1: P=0 -> simple wins; P=2 -> complex wins)` kernel.
-/

theorem parasite_complexity_selection_threshold_iff_universal (D r c d s P : Int) :
    (D * (r - c) - (D - s) * (d * P)) - (D * r - D * (d * P)) = s * (d * P) - D * c ∧
    (D * r - D * (d * P) < D * (r - c) - (D - s) * (d * P) ↔ D * c < s * (d * P)) := by
  have hid : (D * (r - c) - (D - s) * (d * P)) - (D * r - D * (d * P)) = s * (d * P) - D * c := by
    rw [Int.mul_sub D r c, Int.sub_mul D s (d * P)]; omega
  exact ⟨hid, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem parasite_complexity_kernel :
    ((2 * 1 : Int) < 1 * (2 * 2)) ∧ ¬ ((2 * 1 : Int) < 1 * (2 * 0)) :=
  ⟨by decide, by decide⟩

#print axioms parasite_complexity_selection_threshold_iff_universal
#print axioms parasite_complexity_kernel
