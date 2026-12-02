# Persistence of Square-Free Monomial Ideals in Six Variables (`arXiv:2612.01065`): Constructive Lean 4 Proofs of `lem:rounding`, `lem:propagate`, `prop:cube` & Exhaustive 32,768-Graph `lem:matching` Audit

- **Original Paper:** Mircea Cimpoeaş, Mehrdad Nasernejad, Ayesha Asloob Qureshi & Jonathan T. Toledo, *"Persistence of square-free monomial ideals in six variables"*, [arXiv:2612.01065](https://arxiv.org/abs/2612.01065) (December 2026).
- **Author Attribution & Provenance:** All definitions, theorem statements, and proof architecture (`lem:rounding`, `lem:four`, `lem:propagate`, `prop:square`, `lem:matching`, `prop:cube`, `main`) belong exclusively to Mircea Cimpoeaş, Mehrdad Nasernejad, Ayesha Asloob Qureshi, and Jonathan T. Toledo. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the core combinatorial-algebraic pillars plus an exhaustive, pure-integer/pure-`Q` verification of `lem:matching` over all `2^15 = 32,768` labeled 6-vertex simple graphs and `lem:rounding` / `lem:four` / `prop:square` Case 3.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/SixVarMonomialPersistence.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate, `< 3s`):

1. **`lem_rounding_complement_duality`** (`[propext, Quot.sound]`) — Formalizes **Lemma `lem:rounding`(iii)** for arbitrary `{0,1}` column vectors with cleared-denominator integer weights `ws` summing to `r * D`: proves `sum(D - w_j) = (m - r) * D`, the exact complementary load identity `wLoad(compW D ws, compU us) = (m - r)*D - D*ones(us) + wLoad(ws, us)`, and the exact subset-rounding equivalence `selSum sel us <= b <-> unselCompSum sel us <= (m - r) - ones(us) + b` for every `r`-subset mask `sel`.
2. **`lem_rounding_single_column_fits`** (`[propext, Quot.sound]`) — Formalizes **Lemma `lem:rounding`(i)**: proves that under strictly positive weights `0 < w_j`, `D > 0`, and `wLoad ws us <= D * b`, every single column `u_k` satisfies `u_k <= b`, ruling out `r = 1` (and by complementary duality ruling out `m - r = 1`, hence `r, m - r >= 2`).
3. **`prop_cube_cd_divisibility_and_propagate_invariance`** (`[propext, Quot.sound]`) — Formalizes BOTH algebraic engines of Section 5:
   - **Lemma `lem:propagate` (`eq:tests`) shift invariance:** proves that `(s, b) -> (s + 1, b + 1_F)` leaves BOTH `sum_{i notin F} b_i` and `sum_{i in F} (s - b_i)` strictly invariant for all `s`, `F`, `b`;
   - **Proposition `prop:cube` linear system:** proves `(3 - b_i) * b_i = 2` for `b_i in {1, 2}` and that `2p + v - q = 4`, `u - p + 2q = 4`, `u + v = 6` force `3p = u` and `3q = v`, hence `(u, v) in {(0, 6), (3, 3), (6, 0)}`.
4. **`k3_plus_k3_cross_edge_and_no_pm_cert`** (**ZERO AXIOMS** via `rfl`) — Pure kernel certificate establishing:
   - `K_3 + K_3` on `6` vertices is `2`-regular (explicit half-integral fractional perfect matching `1/2`), contains `0` of the `15` perfect matchings of `K_6`, and adding ANY of the `9` cross-edges `(x, y) in {0,1,2} x {3,4,5}` immediately yields a perfect matching (the concluding step of **Lemma `lem:matching`**);
   - The `10`-triple intersecting family of **Proposition `prop:square` Case 3** is pairwise intersecting with every unordered pair of `[6]` contained in exactly `2` triples.

## 2. Exact Zero-Float Verification (`src/verify_six_var_persistence.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: a58c67d6b932895e`, `OVERALL: ALL PASS`, `0.52s`):

- **Exhaustive `32,768`-graph audit of Lemma `lem:matching`:** partitions ALL `2^15 = 32,768` labeled simple graphs on `6` vertices constructively into:
  - `24,823` graphs with an explicit `3`-edge perfect matching,
  - `7,935` graphs with an explicit Farkas independent set `I` satisfying `|N(I)| < |I|` (proving algebraically that no fractional perfect matching exists), and
  - **EXACTLY `10` graphs (`K_3 + K_3` partitions, `0` anomalies)** with a fractional perfect matching and no perfect matching.
- **Lemmas `lem:rounding` & `lem:four`:** verifies exact complementary rounding duality on all `15` `2`-subsets in the `3`-regular Case A (`d_i = 3`) and constructs an explicit non-uniform Case B (`deg = [2,4,3,3,3,3]`, `b = [1,3,2,2,2,2]`) certifying disjoint supports of `alpha, beta`, `delta(P) = delta(W \ P)`, `x^b = X g g'`, and `x^b in overline(I^4) \ I^4`.
- **Proposition `prop:square` Case 3 & Lemma `lem:propagate`:** verifies Claim 2 on all `20/20` triples `E`, Claim 3 socle property of `w = X x_i x_j` on all `15/15` pairs, and `54` shift-invariance checks (plus sharpness at `s = 3, b = 1, |F| = 2`, where both tests equal `4 > 3`).
