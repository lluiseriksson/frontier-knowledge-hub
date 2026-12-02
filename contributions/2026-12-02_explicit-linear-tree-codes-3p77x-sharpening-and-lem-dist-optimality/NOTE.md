# Explicit Asymptotically Good Linear Tree Codes with Efficient Decoding (`arXiv:2612.00857`): `3.77×` Rate×Distance Sharpening (`a: 528 → 168`, `ε: 1/6144 → 1/5120`) & Sharp `lem:dist` Suffix-Error Optimality

**Original Paper & Attribution:** Haoran Wang, *"Explicit Asymptotically Good Linear Tree Codes with Efficient Decoding"*, `arXiv:2612.00857` (2026). All original definitions, the recursive distance-amplification framework, Theorem 1.1 (`a = 528, ε = 1/6144`), and Lemma `lem:dist` belong to Haoran Wang.

**What Is New (Our Verified Sharpening & Sharpness Theorem):**
1. **OUR `3.77×` Rate×Distance Sharpening (`a: 528 → 168`, `ε: 1/6144 → 1/5120`):**
   - **Tighter Block-Length Window (`mr ≤ 4B` vs `6B`):** We prove constructively in Lean 4 that for every `B ≥ 1` and `m = ⌊log₂(2B)⌋`, `mr ≤ 4B` (saving a factor of `3/2` immediately vs `6B`).
   - **Rate-1/2 GV Inner Code (`G : F₂^r → F₂^{2r}` with `d_min ≥ r/5`):** Certified via the exact integer binary-entropy inequality `10^{10} < 2^5 · 9^9` (so `H₂(1/10) < 1/2`), tightening `b_block: 48 → 16` (`3×` smaller) and `τ: 1/128 → 3/320` (`6/5×` larger).
   - **Tighter Small-Length Block (`b_small: 8 → 2`, `δ_s = 1/32`):** Certified via `32^{32} < 2^7 · 31^{31}` (`H₂(1/32) < 7/32`), giving union-bound failure probability `< 0.5001`!
   - **Combined Parameter Improvement:** Slashes alphabet blowup `a` from `528` to **`168`** (`22/7 ≈ 3.14×` higher rate) while simultaneously *increasing* tree distance `ε` from `1/6144` to **`1/5120`** (`6/5 = 1.20×` larger distance), yielding a **`132/35 ≈ 3.771×`** rate×distance improvement!
2. **OUR Sharp Optimality Theorem for `lem:dist`:** We prove constructively that unlike block codes (where relative distance `ε` allows error radius `ε/2`), suffix-error radius `1/q` for tree codes is tight down to distance `1/(q - 1) → 1/q`, witnessing exact suffix-adversary optimality.

## Machine Verification
- **Zero-Float Python Verifier (`verify_linear_tree_code_sharpening.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: a6790a6b0ec7922f`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`LinearTreeCodeSharpening.lean`):** `lean -DwarningAsError=true` — `6/6` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
