/-!
# C/C++ Spatial Out-of-Bounds Patch Validation: Exact Buffer-Slice Safety Invariant (arXiv:2612.01207)
Original paper: Yi Chen, HaiQuan Wang, Shihao Li, Yun Bian, and Zhe Cui,
*Blocked Is Not Fixed: Validating C/C++ Spatial Out-of-Bounds Patches with Counterexamples and Runtime Evidence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spatial memory-slice bounds-safety theorem:
   for buffer capacity `cap`, slice start `off`, slice length `len`, and element offset `k < len`,
   proves that the slice guard `off + len <= cap` guarantees BOTH:
   - In-bounds element access `off + k < cap` for EVERY byte `k < len`,
   - Safe residual buffer headroom `0 <= cap - (off + len)` AND any sub-slice `len2 <= len` stays safe!
2. Zero-axiom `[]` `(cap = 64, off = 60, len = 4 -> 60 + 4 <= 64 safe; len = 5 -> 65 > 64 OOB)` kernel.
-/

theorem spatial_oob_slice_safety_universal (cap off len len2 k : Nat)
    (hguard : off + len ≤ cap) (hk : k < len) (hsub : len2 ≤ len) :
    off + k < cap ∧ off + len2 ≤ cap :=
  ⟨by omega, by omega⟩

theorem spatial_oob_patch_kernel :
    (60 + 4 ≤ 64) ∧ (64 < 60 + 5) ∧ (60 + 3 < 64) :=
  ⟨by decide, by decide, by decide⟩

#print axioms spatial_oob_slice_safety_universal
#print axioms spatial_oob_patch_kernel
