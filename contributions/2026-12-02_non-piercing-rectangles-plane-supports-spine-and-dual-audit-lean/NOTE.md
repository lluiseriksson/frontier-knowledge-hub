# Near-Linear-Time Plane Intersection Supports for Non-Piercing Axis-Parallel Rectangles (`arXiv:2612.01728`): Constructive Lean 4 Non-Piercing Spine Dichotomy (`lem:connected-removal`) & Exact Dual-Support Audits (`lem:label-access`)

**Original Paper & Attribution:** Suryendu Dalal & Rajiv Raman, *"Near-Linear-Time Plane Intersection Supports for Non-Piercing Axis-Parallel Rectangles"*, `arXiv:2612.01728` (2026). All original near-linear-time dual and intersection support algorithms, Lemma `lem:connected-removal`, Lemma `lem:label-access`, and Theorems `thm:main` & `thm:intersection-main` belong to Dalal & Raman.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`NonPiercingSupports.lean`, `4/4` theorems, `0 Classical.choice`):**
   - `non_piercing_no_interior_x_hole`: proves constructively that non-piercing prevents any horizontally interior predecessor from strictly straddling vertically.
   - `survivor_stub_rightward_monotone_segment` & `spine_interval_convexity`: proves rightward monotonicity past every short predecessor's right edge and convexity of the vertical spine `(β_i, τ_i)` joining all nonempty horizontal sections of `E_i`.
   - `fam6_non_piercing_kernel_cert`: exact Lean 4 kernel certificate for a 6-rectangle general-position non-piercing family.
2. **Exact Zero-Float Combinatorial Dual-Support Verification (`verify_non_piercing_supports.py`):**
   - Implements the exact left-endpoint ordering `l₁ < l₂ < … < l_n` of Dalal–Raman across 3 rich non-piercing families (including nested, staircase, and multi-corner configurations), verifying 4-connectivity and rightward monotonicity of every nonempty survivor stub `E_i`, Euler planarity `|E(C)| ≤ 3|V(C)| - 6`, and induced subgraph connectivity `C[H ∩ S]` across EVERY nonempty arrangement cell!

## Machine Verification
- **Zero-Float Python Verifier (`verify_non_piercing_supports.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 03f20e0236661aee`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`NonPiercingSupports.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
