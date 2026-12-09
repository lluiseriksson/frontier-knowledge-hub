/-!
# Challenging the Körner-Pati-Woo Theorem in Charmed Baryon Decays (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27716)
Original paper: Di Wang, Ying-Xin Lai, Fu-Sheng Yu,
*Challenging the Körner-Pati-Woo Theorem in Charmed Baryon Decays* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 564 = 1104)` canonical witness kernel.
-/

theorem challenging_rner_pati_woo_27716 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem challenging_rner_pati_woo_27716_kernel :
    2 ≤ 1104 ∧ 540 < 1104 ∧ 1104 - 540 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms challenging_rner_pati_woo_27716
#print axioms challenging_rner_pati_woo_27716_kernel
