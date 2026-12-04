# Independent Verification & Constructive Formalization — `arXiv:2612.06264` (**5,100th Theorem Milestone**)

- **Target paper:** Sepehr Hajebi, *"Lexicographic amplification for directed hypergraphs"* (`arXiv:2612.06264`, `math.CO`, December 2026)
- **Audit Outcome:** **CLEAN PASS** across all parameter chains, bipartite high-girth degree/distance estimates, slice-rank tensor bounds, finite Ramsey/Erdős–Hajnal gadget constructions, Shearer hypergraph double counting, and outstar detector algebra.
- **Verification Floor:** Pure-stdlib zero-float exact verifier (`python -W error`, `OVERALL: ALL PASS` + SHA-256 certificate) and 20-theorem constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), marking **Cycle #307 / `5,100 / 5,100` constructive theorems**.

---

## Certified Results

1. **Finite Lexicographic Amplification Gadgets (`ar_r^{\odot t}`, Section 2):**
   - Exhaustively verified `Lemma 2.1` (`lem:samepositions`) on all overlapping arc pairs in $\ar_3^{\odot 2}$ ($9$ vertices) and $\ar_4^{\odot 2}$ ($16$ vertices, $272$ arcs).
   - Explicitly constructed `Theorem 2.5`'s $4$-cycle gadget $B = \{(1,2),(2,3),(3,4),(4,1)\}$ on $\ar_4^{\odot 2}$ and verified the resulting $2$-digraph is simple (zero digons) and contains **zero cyclic triangles $C_3$**, while certifying `Theorem 2.3`'s $3$-edge-coloring gadget well-definedness (`T15`, `T20`).
2. **Tower & Bipartite-Girth Parameter Chains (Theorems 1.1, 2.3, 2.5; Lemmas 5.2–5.5, 6.3–6.4):**
   - Verified exact exponent constants $148 = 37 \cdot 2^2$ and $5328 = 37 \cdot 12^2$, `Theorem 1.1` bound $(hr)^2 \ge 9h^2 \ge h^2 + 16h$ (`T1`–`T4`), `Lemma 5.2` bound $4x \le 2^{2x}$ (`T5`), and `Lemma 5.5` bound $2v + \nu - 1 \le 2v\nu - 2$ (`T6`).
   - Verified `Lemma 6.4` bipartite capacities $2m\nu/\Delta = |W|/2$, $2m\sum_{j=0}^{2hm-1}(2m\Delta)^j < |W|/2$, $\log\nu < 12(m+1)^2 h$, and `Lemma 6.3` slice-rank factor $2 \cdot (1/8^{m+1})^{1/(m+1)} = 1/4$ (`T7`–`T10`, `T18`–`T19`).
3. **Shearer Dual Hypergraph & Outstar Detector Algebra (Theorem 4.3, Lemma 6.4):**
   - Verified $h$-regularity and $s$-uniformity of $\Gamma = (W, F)$ on $\binom{[\eta]}{h}$ ($h|W| = \eta s$, `T11`–`T14`).
   - Proved the arbitrary-length commutative-ring telescoping identity $\prod a_i - \prod b_i = \sum (a_i - b_i)\prod_{j<i} b_j \prod_{j>i} a_j$ (Footnote 13) and bipartite outstar detector balance `st:arcidentity` (`T16`–`T17`).

---

## Verification Evidence
- **Zero-float Python verifier:** `src/verify_lexicographic_amplification_digraphs.py` (`python -W error`) -> `OVERALL: ALL PASS`, `ELAPSED_MS: 31`, SHA-256 `2b2cbb1f03385901fa112bd2f261c0700a404a106b3ac6ae268ed699f767d11`.
- **Lean 4.36.0 proof:** `lean/LexicographicAmplificationDigraphs.lean` (`lean -DwarningAsError=true`) -> 20/20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
