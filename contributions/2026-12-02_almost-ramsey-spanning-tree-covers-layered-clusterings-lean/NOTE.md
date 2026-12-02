# Near-Optimal Almost-Ramsey Spanning Tree Covers via Layered Clusterings (`arXiv:2612.01837`): Constructive Lean 4 Proof of Bidirectional Shifted-Cut Reduction & Exact Concrete Graph Certificates

**Original Paper & Attribution:** Michael Elkin & Idan Shabat, *"Near-Optimal Almost-Ramsey Spanning Tree Covers, via Layered Clusterings"*, `arXiv:2612.01837` (2026). All original layered-clustering constructions, bidirectional reductions between almost-Ramsey spanning tree covers and layered clusterings, and stretch bounds belong to Elkin & Shabat.

**What Is Verified & Formalized Here:**
1. **Zero-Float Exact Combinatorial Verification (`verify_almost_ramsey_tree_covers.py`):**
   - Exhaustively verifies the shifted-cut backward-reduction pigeonhole containment across `264` parameter configurations.
   - Verifies exact bidirectional tree-cover ↔ layered-clustering realizations on concrete benchmark graphs `C₁₂ (s=3, α=1)`, `Q₃ (s=2, α=3)`, and the Petersen graph `(s=5, α=1)`.
2. **Constructive Lean 4 Formalization (`AlmostRamseyTreeCovers.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `backward_reduction_shifted_cut_cluster_containment`: constructive proof that the shifted-cut layered clustering contains every small-distance ball inside a single cluster.
   - `forward_reduction_cluster_diameter_stretch`: constructive stretch bound from bounded-diameter layered clusters to spanning tree covers.
   - `stretch_vs_girth_and_gupta`: exact comparison of Elkin–Shabat stretch against the girth lower bound and Gupta's classical bound.
   - `k2_stretch_benchmarks`: zero-axiom kernel verification of the `k = 2` stretch benchmarks.

## Machine Verification
- **Zero-Float Python Verifier (`verify_almost_ramsey_tree_covers.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 165a58165b82d7b9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`AlmostRamseyTreeCovers.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
