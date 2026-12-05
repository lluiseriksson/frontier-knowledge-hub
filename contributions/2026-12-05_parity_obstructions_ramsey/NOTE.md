# Cycle #429 — Parity Obstructions to Precompact Ramsey Expansions (`arXiv:2611.38698`)

**Authors:** Sofia Brenner, Jan Hubička, Colin Jahel, Jaroslav Nešetřil  
**Domain:** `math.LO` / `math.CO` (Structural Ramsey Theory, Fraïssé Limits, EPPA)  
**Deliverables:**
- `verify_parity_obstructions_ramsey.py` — Pure-stdlib zero-float $\mathbb{F}_2$ rank, matrix algebra, and exhaustive finite-space verifier (`python -W error`, `OVERALL: ALL PASS`)
- `ParityObstructionsRamsey.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_parity_obstructions_ramsey.json` — Deterministic SHA-256 certificate (`74ac9361e2d19f5d51b9b8f515f291d2f9526060a46963e37d28f3917e95da30`)

## Audited Results
1. **Boolean–BANANA (`K_bool`, Proposition `prop:pre-banana-fraisse` & Theorem `thm:pre-banana-colouring`):**
   - Verified parity star-matrix strong amalgamation (`mu_D(d^a_{ij})`) across matched row/column parity distributions, plus odd subset-sum surjectivity (`Lemma lem:pre-banana-subset-sums`) covering all `q/2` odd residues in `Z/qZ` for `q in {2, 4, 8, 16}`.
2. **Folkman–BANANA (`K_folk`, Theorem `thm:folkman-infinite-degree`):**
   - Constructed explicit subset witnesses $S_r$ realizing every odd residue of $N_C(x, y) \pmod q$ for $q \in \{4, 8\}$.
3. **BANANA (`K`, Lemma `lem:completion` & Proposition `prop:residue-surjectivity`):**
   - Verified dual completion $(L \oplus R^*, R \oplus L^*)$ restores full $\mathbb{F}_2$-rank (`rank = 5` on a degenerate `2 x 3` pairing) and verified $(1 + z)^{q-1} = \sum_{j=0}^{q-1} z^j$ in $\mathbb{F}_2[z]/(z^q - 1)$.
   - Exhaustively verified Proposition `prop:residue-surjectivity` with non-diagonal $P^{\mathsf T} Q = I_D$ and nontrivial affine shifts over ALL pairs $(u, v) \in \mathbb{F}_2^D \times \mathbb{F}_2^D$:
     - `q = 4, D = 3` (`64` pairs): residue counts `[15, 35, 13, 1]` (all odd).
     - `q = 8, D = 7` (`16,384` pairs): residue counts `[1215, 4455, 5643, 3555, 1245, 245, 25, 1]` (all odd).
4. **Symplectic $\mathbb{F}_2$-Spaces (`K_sp`, Lemma `lem:quadratic-residues` & Theorem `thm:symplectic-degree`):**
   - Verified `2q = 8`-dimensional decomposition $W \perp H$ (`dim W = 6`), nondegenerate polar form $b_p$, Gauss sum $T = 8$ ($T^2 = 2^{2d} = 64$), and exhaustive all-odd fiber counts `[27, 27, 9, 1]` modulo `4` on $w + W$.
