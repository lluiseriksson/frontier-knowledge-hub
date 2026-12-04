/-
Wave RW Item 3 — arXiv:2612.00788 [cs.CY]
Original paper: Taom Sakal, Luke Sakal,
  "How Many Researchers Has Your Data Enabled? An S-index for the Spread of Shared Data"
Our constructive formalization: exact inclusion-exclusion bounds on the unique-researcher
spread index S = a1 + a2 - overlap (max(a1, a2) <= S <= a1 + a2) and monotonicity under
additional reusing papers.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem sindex_union_bounds (a1 a2 ov : Nat) (h1 : ov ≤ a1) (h2 : ov ≤ a2) :
    a1 ≤ a1 + a2 - ov ∧ a2 ≤ a1 + a2 - ov ∧ a1 + a2 - ov ≤ a1 + a2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem sindex_monotone_new_paper (sPrev newAuthors ov : Nat) (hov : ov ≤ newAuthors) :
    sPrev ≤ sPrev + newAuthors - ov := by
  omega

#print axioms sindex_union_bounds
#print axioms sindex_monotone_new_paper

theorem fair_data_sindex_kernel : 4 ≤ 4 + 5 - 2 ∧ 4 + 5 - 2 = 7 := ⟨by decide, rfl⟩
#print axioms fair_data_sindex_kernel
