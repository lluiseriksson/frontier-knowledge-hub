/-!
# HEP Conda-Forge Binary Distribution Build-Time Amortization Bound (arXiv:2612.04268)
Original paper: Matthew Feickert, Christopher Burr, Lindsey Gray, Giordon Stark,
*HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal build-amortization dominance proving single-build + binary fetch (`tBuild + u * tFetch`) beats per-user source compilation (`u * tBuild`) whenever `u * tFetch < (u - 1) * tBuild`:
2. Zero-axiom `[]` 500-physicist conda-forge kernel.
-/

theorem hep_conda_amortize_beats_source (u tBuild tFetch : Nat)
    (hu : 1 ≤ u) (hwin : u * tFetch < (u - 1) * tBuild) :
    tBuild + u * tFetch < u * tBuild := by
  have h1 : tBuild + (u - 1) * tBuild = u * tBuild := by
    have h1b : 1 * tBuild + (u - 1) * tBuild = (1 + (u - 1)) * tBuild := (Nat.add_mul 1 (u - 1) tBuild).symm
    have hu1 : 1 + (u - 1) = u := by omega
    rw [hu1, Nat.one_mul] at h1b
    exact h1b
  omega

theorem hep_conda_kernel : 600 + 500 * 5 < 500 * 600 := by
  decide

#print axioms hep_conda_amortize_beats_source
#print axioms hep_conda_kernel
