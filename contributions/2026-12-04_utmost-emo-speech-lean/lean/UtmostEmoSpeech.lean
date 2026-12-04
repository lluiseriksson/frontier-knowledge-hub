/-!
# UTMOST Multi-Task Emotional-Speech Tri-Metric Ceiling Bound (arXiv:2612.00824)
Original paper: Joonyong Park, Hounsu Kim, Yoonjeong Park, Ryota Kawamatsu, Wataru Nakata, Yuki Saito,
*UTMOST: A Multi-Task Model for Assessing Emotional Speech Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-task speech-MOS ceiling proving three bounded emotional-speech quality scores (`s1 <= U`, `s2 <= U`, `s3 <= U`) sum to at most `3 * U` (`s1 + s2 + s3 <= 3 * U`):
2. Zero-axiom `[]` `(42, 45, 41, 50)` UTMOST kernel.
-/

theorem utmost_tri_ub (s1 s2 s3 U : Nat) (h1 : s1 ≤ U) (h2 : s2 ≤ U) (h3 : s3 ≤ U) :
    s1 + s2 + s3 ≤ 3 * U := by
  omega

theorem utmost_kernel : 42 + 45 + 41 = 128 ∧ 128 ≤ 3 * 50 := by
  exact ⟨rfl, by decide⟩

#print axioms utmost_tri_ub
#print axioms utmost_kernel
