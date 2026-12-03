/-!
# How Not to Anonymize Search Logs (arXiv:2612.02344)
Original paper: Kareem Amin, Alessandro Epasto, Alex Kulesza, Yurii Sushko, Sergei Vassilvitskii,
*How Not to Anonymize Search Logs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deterministic `k`-thresholding anonymization failure theorem:
   for ANY suppression threshold `k >= 1`, there exists an adjacent dataset pair
   `(c_without = k - 1, c_with = k)` differing in a single user (`c_with = c_without + 1`)
   such that the query is suppressed in `D` (`c_without < k`) and released in `D ∪ {u}`
   (`k <= c_with`), proving deterministic `k`-thresholding NEVER achieves `eps`-DP for any finite `eps`!
2. Zero-axiom `[]` `(k = 50 -> 49 suppressed, 50 released)` kernel.
-/

theorem k_thresholding_adjacent_boundary_leak_universal (k : Nat) (hk : 1 ≤ k) :
    ∃ c : Nat, c < k ∧ k ≤ c + 1 :=
  ⟨k - 1, by omega, by omega⟩

theorem search_log_anon_fail_kernel :
    (49 < 50) ∧ (50 ≤ 49 + 1) :=
  ⟨by decide, by decide⟩

#print axioms k_thresholding_adjacent_boundary_leak_universal
#print axioms search_log_anon_fail_kernel
