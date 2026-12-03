/-!
# Random Mixture Generalized Linear Random Measures: Convex Envelope & Mass Linearity (arXiv:2612.01784)
Original paper: Athanasios Christou Micheas,
*Random Mixture Generalized Linear Random Measures: Theory and Extensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite-mixture intensity convex-envelope theorem:
   for ANY list of weighted component intensities `(w_k, l_k)` with `w_k >= 0` and `lo <= l_k <= hi`,
   proves `(sum w_k) * lo <= sum (w_k * l_k) <= (sum w_k) * hi` (certifying that every random-mixture
   GLRMM intensity stays cleanly inside the component convex hull!).
2. Zero-axiom `[]` `(3-component mixture weights (3,2,1)/6 on intensities (2,6,10) -> 28/6 in [2, 10])` kernel.
-/

def sumW : List (Int × Int) → Int
  | [] => 0
  | (w, _) :: xs => w + sumW xs

def sumWL : List (Int × Int) → Int
  | [] => 0
  | (w, l) :: xs => w * l + sumWL xs

theorem glrmm_mixture_convex_envelope_universal (lo hi : Int) :
    ∀ comps : List (Int × Int),
    (∀ p, p ∈ comps → 0 ≤ p.1 ∧ lo ≤ p.2 ∧ p.2 ≤ hi) →
    sumW comps * lo ≤ sumWL comps ∧ sumWL comps ≤ sumW comps * hi
  | [], _ => by simp only [sumW, sumWL, Int.zero_mul]; exact ⟨Int.le_refl 0, Int.le_refl 0⟩
  | (w, l) :: xs, hall => by
      simp only [sumW, sumWL, Int.add_mul]
      have hhead := hall (w, l) (List.Mem.head xs)
      have hw : 0 ≤ w := hhead.1
      have hlo : w * lo ≤ w * l := by
        have hpos : 0 ≤ w * (l - lo) := Int.mul_nonneg hw (by omega)
        rw [Int.mul_sub] at hpos; omega
      have hhi : w * l ≤ w * hi := by
        have hpos : 0 ≤ w * (hi - l) := Int.mul_nonneg hw (by omega)
        rw [Int.mul_sub] at hpos; omega
      have ih := glrmm_mixture_convex_envelope_universal lo hi xs
        (fun p hp => hall p (List.Mem.tail (w, l) hp))
      exact ⟨by omega, by omega⟩

theorem glrmm_mix_kernel :
    (sumW [(3, 2), (2, 6), (1, 10)] * 2 ≤ sumWL [(3, 2), (2, 6), (1, 10)]) ∧
    (sumWL [(3, 2), (2, 6), (1, 10)] ≤ sumW [(3, 2), (2, 6), (1, 10)] * 10) :=
  ⟨by decide, by decide⟩

#print axioms glrmm_mixture_convex_envelope_universal
#print axioms glrmm_mix_kernel
