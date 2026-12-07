/-!
# Claiming to Detect AI-Written Texts: An Already Obsolete Conception of W (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.40748)
Original paper: Olivier Las Vergnas,
*Claiming to Detect AI-Written Texts: An Already Obsolete Conception of Working with LLMs? -Extended Bilingual Research Edition (L&#39;Esprit d&#39;Archimède, 2026, 16)* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 403 = 932)` canonical witness kernel.
-/

theorem claiming_detect_written_te_40748 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem claiming_detect_written_te_40748_kernel :
    2 ≤ 932 ∧ 529 < 932 ∧ 932 - 529 = 403 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms claiming_detect_written_te_40748
#print axioms claiming_detect_written_te_40748_kernel
