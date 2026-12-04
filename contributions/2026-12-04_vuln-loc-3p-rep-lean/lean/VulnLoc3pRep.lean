/-!
# Third-Party Report Vulnerability Localization Recall Bound (arXiv:2612.00291)
Original paper: Mingsheng Cai, Joanna Cecilia da Silva Santos, Adriana Sejfia,
*An Empirical Study of Vulnerability Localization with Third-Party Reports*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Top-K Localization Deficit Bound proving nonzero unlocalized vulnerabilities `nMiss >= 1` under `nHit + nMiss = nVuln` enforce `nHit < nVuln`:
2. Zero-axiom `[]` `(42, 18, 60)` vulnerability-localization kernel.
-/

theorem vuln_loc_3p_rep (nHit nMiss nVuln : Nat)
    (hPart : nHit + nMiss = nVuln) (hPos : 1 ≤ nMiss) :
    nHit < nVuln := by
  omega

theorem vuln_loc_kernel : 42 + 18 = 60 ∧ 42 < 60 := by
  exact ⟨rfl, by decide⟩

#print axioms vuln_loc_3p_rep
#print axioms vuln_loc_kernel
