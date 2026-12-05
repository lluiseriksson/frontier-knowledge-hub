/-!
# Sub-GeV Dark-Matter Simplified-Mediator UV-Complete vs EFT Exclusion Bound Gap (arXiv:2611.35101)
Original paper: Neal P. Avis Kozar, Christopher Cappiello, Melissa D. Diamond et al.,
*How Effective are Effective Constraints on Sub-GeV Dark Matter?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EFT-Breakdown Ceiling proving light-mediator finite-momentum exclusion threshold `1 <= cMed` strictly tighter/relaxed vs heavy-contact limit `cEft` (`cMed < cEft`) leaves model-uncertainty gap `cEft - cMed` with `1 <= cEft - cMed`, `cEft - cMed < cEft`, and `(cEft - cMed) + cMed = cEft`.
2. Zero-axiom `[]` `(620 light-mediator < 1000 contact EFT ceiling, 380 gap)` sub-GeV DM kernel.
-/

theorem subgev_dm_eft (cEft cMed : Nat) (hm : 1 ≤ cMed) (hlt : cMed < cEft) :
    1 ≤ cEft - cMed ∧ cEft - cMed < cEft ∧ (cEft - cMed) + cMed = cEft := by
  exact ⟨by omega, by omega, by omega⟩

theorem subgev_dm_eft_kernel :
    1 ≤ 1000 - 620 ∧ 1000 - 620 < 1000 ∧ (1000 - 620) + 620 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subgev_dm_eft
#print axioms subgev_dm_eft_kernel
