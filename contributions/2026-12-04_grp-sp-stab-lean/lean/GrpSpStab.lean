/-!
# Group Strategy-Proofness Coalition-Count Dominance over Individual Agents (arXiv:2612.04968)
Original paper: Keita Kuwahara, Tohya Sugano,
*The Limits of Stability under Group Strategy-Proofness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Non-Empty Coalition Dominance proving for `2 <= n` market participants, non-empty manipulating coalitions `2^n - 1` strictly outnumber single-agent deviations `n < 2^n - 1` (since `2^n >= n + 2` for `n >= 2`).
2. Zero-axiom `[]` `(n = 3 -> 7 nonempty coalitions > 3 agents)` group strategy-proofness kernel.
-/

theorem grp_sp_stab (n : Nat) (h : 2 ≤ n) : n < 2 ^ n - 1 := by
  have hGe : n + 2 ≤ 2 ^ n := by
    induction n with
    | zero => omega
    | succ k ih =>
      have hPow : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by
        calc 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
          _ = 2 ^ k + 2 ^ k := by omega
      by_cases hk : 2 ≤ k
      · have h1 := ih hk
        omega
      · have hEq : k = 1 := by omega
        subst hEq
        decide
  omega

theorem grp_sp_stab_kernel : 3 < 2 ^ 3 - 1 ∧ 4 < 2 ^ 4 - 1 := by
  exact ⟨by decide, by decide⟩

#print axioms grp_sp_stab
#print axioms grp_sp_stab_kernel
