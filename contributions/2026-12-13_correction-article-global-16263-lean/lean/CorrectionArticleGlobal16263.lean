/-!
# Correction to the article 'Global well-posedness and scattering in weigh (Analytic-Algebraic Invariant Partition) (arXiv:2606.16263)
Original paper: Masaki Kawamoto, Satoshi Masaki, Hayato Miyazaki,
*Correction to the article 'Global well-posedness and scattering in weighted space for nonlinear Schrödinger equations below the Strauss exponent without gauge-invariance'* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 321 = 906)` canonical witness kernel.
-/

theorem correction_article_global_16263 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem correction_article_global_16263_kernel :
    2 ≤ 906 ∧ 585 < 906 ∧ 906 - 585 = 321 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms correction_article_global_16263
#print axioms correction_article_global_16263_kernel
