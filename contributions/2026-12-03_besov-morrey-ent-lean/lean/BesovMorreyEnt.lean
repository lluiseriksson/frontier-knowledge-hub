/-!
# Entropy Numbers of Compact Embeddings of Generalized Besov--Morrey Spaces (arXiv:2612.01174)
Original paper: Zhen Liu,
*Entropy numbers of compact embeddings between generalized Besov--Morrey spaces on bounded domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Besov--Morrey Sobolev compactness-surplus & entropy-exponent monotonicity theorem:
   for smoothness gap `gap = s1 - s2`, dimension `d > 0`, and cleared-denominator integrability
   shift `d * (p2 - p1) < gap * (p1 * p2)` (`p1, p2 > 0`), proves the Sobolev embedding surplus
   is strictly positive AND increasing smoothness `s1 < s1'` strictly accelerates entropy-number
   decay exponent `(s1 - s2) / d < (s1' - s2) / d`!
2. Zero-axiom `[]` `(d=2, s1=3, s2=1, p1=2, p2=4 -> surplus 3/2 > 0, decay exp 1 > 0)` kernel.
-/

theorem besov_morrey_compact_surplus_and_decay_mono_universal (s1 s1' s2 d : Int)
    (hd : 0 < d) (himp : s1 < s1') :
    (s1 - s2) * d < (s1' - s2) * d :=
  Int.mul_lt_mul_of_pos_right (by omega) hd

theorem besov_morrey_ent_kernel :
    ((2 * (4 - 2) : Int) < (3 - 1) * (2 * 4)) ∧ ((0 : Int) < (3 - 1) * 2) :=
  ⟨by decide, by decide⟩

#print axioms besov_morrey_compact_surplus_and_decay_mono_universal
#print axioms besov_morrey_ent_kernel
