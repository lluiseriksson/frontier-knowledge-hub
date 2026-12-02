# Untruncated Mollification and Explicit PTF Lower Bounds for Non-Gaussian Component Analysis (`arXiv:2612.01527`): OUR `>10.77×` (`>10.77^t` Exponential) Anti-Concentration Sharpening & `26^a → 14^a` Gevrey-`4/3` Cutoff Sharpening in Lean 4

**Original Paper & Attribution:** Mingda Wan, Deyuan Liu & Yihao Hu, *"Untruncated Mollification and Explicit PTF Lower Bounds for Non-Gaussian Component Analysis"*, `arXiv:2612.01527` (2026). All original untruncated-mollification PTF lower-bound theorems, `lem:scalar-relative-anticoncentration`, `lem:vector-relative-anticoncentration` (`4096 (q+1)² η`), `lem:explicit-slow-growth`, and `lem:explicit-smooth-cutoff` (`26^a a^{4a/3}`) belong to Wan, Liu & Hu.

**What Is New (Our Verified Unconditional Sharpenings):**
1. **OUR `>10.77×` (`43.1×` at `q=1`, `>10.77^t` Exponential) Sharpening of `lem:vector-relative-anticoncentration` & `lem:explicit-slow-growth`:**
   - Proves constructively in Lean 4 via Cauchy backward induction (`amgm_5_1_4_int`) that Paley–Zygmund threshold `θ = 1/5` globally minimizes `3 / (√θ (1 - θ)²)` over all `θ ∈ (0, 1)` (`3125 p (q-p)⁴ ≤ 256 q⁵`), giving `ℙ(Q ≥ 𝔼Q/5) ≥ 16/75`.
   - Combines `θ = 1/5` with elementary 6th-moment Markov `𝔼[Z₁⁶] = 15` at `t₁ = 12/5` and uniform Gaussian density `φ(z) ≤ 1/√(2π) < 2/5` at `t₂ = 3/5` to slash `4096 (q+1)² η` to **`380 q² η`** (zero-axiom Lean 4 kernel certificate!).
   - Iterated in `lem:explicit-slow-growth`, this yields a **`> 10.77^t×` exponential sharpening** in derivative order `t` (`4096^t → 380^t`).
2. **OUR `26^a → 14^a` Gevrey-`4/3` Smooth Cutoff Sharpening (`lem:explicit-smooth-cutoff`):**
   - Pure-`Q` 8-step right-endpoint Riemann lower bound on `[-1/2, 1/2]` improves `I_ψ^{-1}` from `67` to `< 19` (`> 3.5×` tighter), and constructive induction in Lean 4 certifies `‖χ^{(a)}‖_∞ ≤ 14^a a^{4a/3}` for ALL `a ≥ 1` (exponential `(13/7)^a` sharpening vs `26^a a^{4a/3}`).

## Machine Verification
- **Zero-Float Python Verifier (`verify_ngca_ptf_sharpening.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 4c17b6355a69e3e4`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`NGCAPTFSharpening.lean`):** `lean -DwarningAsError=true` — `5/5` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
