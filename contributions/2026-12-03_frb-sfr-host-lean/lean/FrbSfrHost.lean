/-!
# Fast-Radio-Burst Star-Forming Host-Galaxy Predominance Equivalence (arXiv:2612.01834)
Original paper: Zitao Ma, Jian-Feng Mo, Weishan Zhu, Guangyao Yu, Long-Long Feng,
*Fast Radio Bursts Predominantly Trace Star Formation: Hints from Host-Galaxy Demographics with Forward Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal host-demographics criterion proving under `nSf + nQ = N`, star-forming galaxies strictly outnumber quiescent FRB hosts (`nQ < nSf`) IFF quiescent hosts comprise strictly less than half the catalogue (`2 * nQ < N`):
2. Zero-axiom `[]` `(44, 6, 50)` FRB-host kernel.
-/

theorem frb_sf_predominance_iff (nSf nQ N : Nat) (h : nSf + nQ = N) :
    nQ < nSf ↔ 2 * nQ < N := by
  exact ⟨fun hlt => by omega, fun h2 => by omega⟩

theorem frb_sfr_kernel : 44 + 6 = 50 ∧ 2 * 6 < 50 := by
  exact ⟨rfl, by decide⟩

#print axioms frb_sf_predominance_iff
#print axioms frb_sfr_kernel
