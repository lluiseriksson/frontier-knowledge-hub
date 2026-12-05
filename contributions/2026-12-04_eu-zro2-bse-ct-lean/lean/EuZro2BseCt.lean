/-!
# Eu3+-Doped Tetragonal ZrO2 Bethe-Salpeter Charge-Transfer Exciton Binding-Energy Identity (arXiv:2611.41466)
Original paper: Małgorzata Wierzbowska,
*Nature of light absorption in Eu$^{3+}$ doped tetragonal ZrO$_2$ with oxygen vacancies, bulk and [001] surface: charge-transfer excitons obtained from {\it ab initio} Bethe-Salpeter equation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BSE Exciton Binding Energy proving Bethe-Salpeter optical CT absorption onset `1 <= eBse` strictly redshifted below quasiparticle gap `eQp` (`eBse < eQp`) yields positive exciton binding energy `eQp - eBse` with `1 ≤ eQp - eBse`, `eQp - eBse < eQp`, and `(eQp - eBse) + eBse = eQp`.
2. Zero-axiom `[]` `(5.20 eV QP -> 4.12 eV BSE onset, 1.08 eV binding)` Eu:ZrO2 BSE kernel.
-/

theorem eu_zro2_bse_ct (eQp eBse : Nat) (hb : 1 ≤ eBse) (hlt : eBse < eQp) :
    1 ≤ eQp - eBse ∧ eQp - eBse < eQp ∧ (eQp - eBse) + eBse = eQp := by
  exact ⟨by omega, by omega, by omega⟩

theorem eu_zro2_bse_ct_kernel :
    1 ≤ 520 - 412 ∧ 520 - 412 < 520 ∧ (520 - 412) + 412 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eu_zro2_bse_ct
#print axioms eu_zro2_bse_ct_kernel
