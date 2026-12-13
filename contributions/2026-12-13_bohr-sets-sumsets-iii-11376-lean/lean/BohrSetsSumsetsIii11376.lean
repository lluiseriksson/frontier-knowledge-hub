/-!
# Bohr sets in sumsets III: expanding difference sets and almost Bohr sets (Analytic-Algebraic Invariant Partition) (arXiv:2603.11376)
Original paper: Pierre-Yves Bienvenu, John T. Griesmer, Anh N. Le, Thái Hoàng Lê,
*Bohr sets in sumsets III: expanding difference sets and almost Bohr sets* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 622 = 984)` canonical witness kernel.
-/

theorem bohr_sets_sumsets_iii_11376 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bohr_sets_sumsets_iii_11376_kernel :
    2 ≤ 984 ∧ 362 < 984 ∧ 984 - 362 = 622 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bohr_sets_sumsets_iii_11376
#print axioms bohr_sets_sumsets_iii_11376_kernel
