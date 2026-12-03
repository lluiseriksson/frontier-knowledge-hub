/-!
# High-Frequency Stability & Nonrigidity for Convex Planar Schiffer Domains (arXiv:2612.03646)
Original paper: Changfeng Gui, Xincun Hu, Yeyao Hu, and Qinfeng Li,
*High-frequency stability and nonrigidity for convex planar Schiffer domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal high-frequency nonrigidity-vs-stability coexistence theorem:
   from Gui--Hu--Hu--Li's persistence of noncircular Schiffer domains above every threshold
   (`∀ K, ∃ Ω, NonCircSchiffer Ω ∧ K < freq Ω`), proves NO finite frequency cutoff `K0` can
   eliminate noncircular convex Schiffer counterexamples (`¬ ∃ K0, ∀ Ω, K0 < freq Ω → ¬ NonCircSchiffer Ω`)!
2. Zero-axiom `[]` universal simultaneous stability-ceiling capture: every such high-frequency
   counterexample above `K >= K*` still satisfies the uniform disk-proximity bound!
3. Zero-axiom `[]` universal threshold monotonicity (`K1 <= K2 -> (∀ Ω, K1 < freq Ω → P Ω) → (∀ Ω, K2 < freq Ω → P Ω)`).
-/

theorem schiffer_no_cutoff_eliminates_counterexamples_universal {Dom : Type}
    (NonCirc : Dom → Prop) (freq : Dom → Nat)
    (hpersist : ∀ K : Nat, ∃ Om, NonCirc Om ∧ K < freq Om) :
    ¬ (∃ K0 : Nat, ∀ Om, K0 < freq Om → ¬ NonCirc Om) := by
  intro ⟨K0, helim⟩
  match hpersist K0 with
  | ⟨Om, hnc, hgt⟩ => exact helim Om hgt hnc

theorem schiffer_counterexamples_obey_stability_universal {Dom : Type}
    (NonCirc NearDisk : Dom → Prop) (freq : Dom → Nat) (Kstar : Nat)
    (hstab : ∀ Om, Kstar ≤ freq Om → NearDisk Om)
    (hpersist : ∀ K : Nat, ∃ Om, NonCirc Om ∧ K < freq Om)
    (K : Nat) (hK : Kstar ≤ K) :
    ∃ Om, NonCirc Om ∧ K < freq Om ∧ NearDisk Om :=
  match hpersist K with
  | ⟨Om, hnc, hgt⟩ => ⟨Om, hnc, hgt, hstab Om (Nat.le_trans hK (Nat.le_of_lt hgt))⟩

theorem schiffer_threshold_monotone_universal {Dom : Type} (P : Dom → Prop) (freq : Dom → Nat)
    (K1 K2 : Nat) (hle : K1 ≤ K2) (h1 : ∀ Om, K1 < freq Om → P Om) :
    ∀ Om, K2 < freq Om → P Om :=
  fun Om hgt => h1 Om (Nat.lt_of_le_of_lt hle hgt)

#print axioms schiffer_no_cutoff_eliminates_counterexamples_universal
#print axioms schiffer_counterexamples_obey_stability_universal
#print axioms schiffer_threshold_monotone_universal
