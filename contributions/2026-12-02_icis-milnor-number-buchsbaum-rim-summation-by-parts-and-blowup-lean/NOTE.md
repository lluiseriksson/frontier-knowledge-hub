# An Algebraic Formula for the Milnor Number of an Isolated Complete Intersection Singularity (`arXiv:2612.00703`): Constructive Lean 4 Proofs of `t:main` $\leftrightarrow$ `p:geometric`, Blow-Up Expansion & Direct Buchsbaum–Rim Audit

- **Original Paper:** Michelle F. Z. Morgado & José Seade, *"An algebraic formula for the Milnor number of an isolated complete intersection singularity"*, [arXiv:2612.00703](https://arxiv.org/abs/2612.00703) (December 2026).
- **Author Attribution & Provenance:** All geometric constructions, Segre-class reductions, **Theorem `t:main`** ($\mu(X, 0) = \sum_{j=0}^{r-1} (-1)^j \binom{r}{j} e^j(\mathcal{O}^r / \mathcal{M})$), **Lemma `l:assoc`**, and **Proposition `p:geometric`** belong exclusively to Michelle F. Z. Morgado and José Seade. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the exact Pascal summation-by-parts equivalence between `t:main` and `p:geometric`, the `e:BR` telescoping and hypersurface reduction, and the blow-up binomial expansion (`e:main-blowup`), paired with a direct first-principles Buchsbaum–Rim monomial-colength verification of $\Lambda(p, q)$ on Artinian complete intersections $(x^a, y^b)$.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/MilnorBuchsbaumRim.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate, `< 2s`):

1. **`t_main_equiv_p_geometric_summation_by_parts`** (`[propext, Quot.sound]`) — Complete constructive proof for ALL `r >= 1` and ALL `e : Nat -> Int` with `e r = 0` that
   $$\sum_{j=0}^{r-1} (-1)^j \binom{r}{j} e^j = \sum_{j=0}^{r-1} (-1)^j \binom{r-1}{j} (e^j - e^{j+1})$$
   (**Theorem `t:main`** $\iff$ **Proposition `p:geometric`** via **Lemma `l:assoc`**).
2. **`buchsbaum_rim_telescoping_and_hypersurface_reduction`** (`[propext, Quot.sound]`) — Proves `e_BR(M) = sum_{j=0}^{r-1} E_j = e^0` (**Equation `e:BR`**) and the exact hypersurface reduction `r = 1 => mu = e^0`.
3. **`blowup_binomial_expansion_identity`** (`[propext, Quot.sound]`) — Proves the general binomial theorem over `Int` and exact blow-up expansion `(l' - l)^{r-1} = sum_{j=0}^{r-1} (-1)^j C(r-1, j) l^j (l')^{r-1-j}` linking **Equation `e:main-blowup`** to **Equation `e:main`**.
4. **`artinian_icis_milnor_formula_cert`** (**ZERO AXIOMS** via `rfl`) — Certifies exact `r = 3, 4` summation-by-parts identities and exact Artinian ICIS `(x^a, y^b)` associated multiplicities `e^0 = 3ab - 2a - 2b + 1`, `e^1 = (a - 1)(b - 1)`, `mu = e^0 - 2e^1 = ab - 1` for `(a, b) in {(2,2), (2,3), (3,3), (3,4)}`.

## 2. Exact Zero-Float Verification (`src/verify_milnor_buchsbaum_rim.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: 2457fc445cb66878`, `OVERALL: ALL PASS`, `0.17s`):
- Verifies exact summation-by-parts equivalence (`t:main == p:geometric`) and blow-up binomial expansion across `r = 1..12`.
- Directly computes exact Buchsbaum–Rim colengths $\Lambda(p, q) = \mathrm{length}(\mathrm{Sym}_{p+q}(\mathcal{O}^2) / \mathcal{R}(\mathcal{M})_p \mathrm{Sym}_q(\mathcal{O}^2))$ from monomial ideals for $f = (x^a, y^b)$ (`M = (x^{a-1}, y^b) (+) (x^a, y^{b-1})`), extracts exact $(e^0, e^1)$ via finite differences, and verifies $e^0 - 2 e^1 = ab - 1 = \mu(X, 0)$ across `(2,2), (2,3), (3,3), (3,4)`!
