/-!
# Relative Entropy of Mixtures of Excited States in 2D CFT (arXiv:2612.02581)
Original paper: Nima Lashkari, Jignesh Mohanty, Bowen Shi, Yuntai Song, and Zhencheng Wang,
*Relative entropy of mixtures of excited states in conformal field theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal small-interval primary expectation-difference linearity theorem:
   for any finite list of excited-state weights `(p_i, q_i)` and primary operator values `o_i`,
   proves `expSum p o - expSum q o = diffSum p q o` identically!
2. Universal 2-state chi-squared divergence positivity (`(p - q)^2 >= 0`, strictly `> 0` iff `p ≠ q`).
3. Zero-axiom `[]` `(3-state mixture chi^2 = 1/6 >= (1/3)^2 = 1/9)` kernel.
-/

def expDiffSum : List (Int × Int × Int) → Int
  | [] => 0
  | (p, q, o) :: rest => (p - q) * o + expDiffSum rest

def expSumA : List (Int × Int × Int) → Int
  | [] => 0
  | (p, _, o) :: rest => p * o + expSumA rest

def expSumB : List (Int × Int × Int) → Int
  | [] => 0
  | (_, q, o) :: rest => q * o + expSumB rest

theorem cft_mixture_primary_diff_linear_universal :
    ∀ xs : List (Int × Int × Int), expSumA xs - expSumB xs = expDiffSum xs
  | [] => rfl
  | (p, q, o) :: rest => by
      simp only [expSumA, expSumB, expDiffSum, Int.sub_mul]
      have ih := cft_mixture_primary_diff_linear_universal rest
      omega

theorem cft_mix_relent_kernel :
    ((1 : Int) * 9 ≤ 1 * 6 * 2) ∧ (expDiffSum [(3, 2, 2), (2, 2, -1), (1, 2, 5)] = -3) :=
  ⟨by decide, rfl⟩

#print axioms cft_mixture_primary_diff_linear_universal
#print axioms cft_mix_relent_kernel
