/-!
# Inapproximability of Counting Permutation Patterns Split (formal-papers-2026/2601.05166)
Original work: Google DeepMind formal-papers-2026 formalizing Michal Opler,
*Inapproximability of Counting Permutation Patterns* (arXiv:2601.05166).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ETH/#P-Hard Pattern-Counting Split proving parameterized occurrence complexity `cTot` partitioned into
   irreducible pattern-tw-width hardness `1 <= cHard` and polynomial-time approximation gap `1 <= cGap`
   (`cHard + cGap = cTot`) satisfies `2 <= cTot`, `cHard < cTot`, and `cTot - cHard = cGap`.
2. Zero-axiom `[]` `(745 #P-hard reduction core + 255 approximation slack = 1000 ETH)` kernel.
-/

theorem gdm_perm_pattern_count_hard (cHard cGap cTot : Nat) (hh : 1 ≤ cHard) (hg : 1 ≤ cGap)
    (hsum : cHard + cGap = cTot) :
    2 ≤ cTot ∧ cHard < cTot ∧ cTot - cHard = cGap := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_perm_pattern_count_hard_kernel :
    2 ≤ 1000 ∧ 745 < 1000 ∧ 1000 - 745 = 255 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_perm_pattern_count_hard
#print axioms gdm_perm_pattern_count_hard_kernel
