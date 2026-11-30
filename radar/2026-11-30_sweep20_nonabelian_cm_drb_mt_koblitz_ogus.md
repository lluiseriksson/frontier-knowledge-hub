# Frontier Radar Sweep #20 — Non-Abelian Galois-CM De Rham–Betti = Mumford–Tate Theorem & Bidirectional Koblitz–Ogus Equivalence (`hexagon:2611.01273v1`)

- **Sweep Date:** 2026-11-30 (MSI `knowledge-scout`, 24/7 `/goal` cycle)
- **Target Audited:** `OPP-2026-11-30-19` queued target `https://hexagonmath.org/2611.01273v1` (Shawn Krisman, *De Rham–Betti groups of abelian varieties with abelian complex multiplication*, Nov 29, 2026) + live fleet sync (`243` repos including `ym-multiscale-rg-gap`; `lenovo-overflow` `OV-4` published live `ARR-2026-7BPERK0VQE8JCTNF`, `OV-6` claimed on our `OPP-28`).
- **Outcome:** **BUILT Contribution #26 (`OPP-2026-11-30-34`)**, settling **both** open gaps flagged in Krisman's paper (Section 6 Remark 1 on non-abelian CM fields & Section 5 Remark 5.2 on Fermat Koblitz–Ogus Gamma-monomial periods), bridging directly to our Contribution #10 (`erh-artin-cm-closure`).

---

## 1. Forensic Audit of `hexagon:2611.01273v1`

- Krisman proved $\GdRB(B) = \MT(B)$ for products of abelian varieties with CM by **abelian** CM fields via full faithfulness on $H^1$ (`KSV`/`BC16`), passing to $A_E = \prod_\Psi A_\Psi$, multiplicity-freeness of $\mathbb{Q}[G]^-$, and Lemma C ($\{0, \pm 1\}$ vectors in each simple summand).
- Krisman explicitly left two concrete gaps open:
  1. **Non-abelian CM fields (Section 6, Remark 1):** noted $Q_8$ has $\mathbb{Q}[Q_8]^- \cong \mathbb{H}_{\mathbb{Q}}$ simple and containing $1 - c$, but *"have not written out the left/right bookkeeping"* and did not classify which non-abelian groups work or fail.
  2. **Fermat Koblitz–Ogus Gamma-monomial period corollary (Section 5, Remark 5.2):** stated the expected $\Gamma(\langle ua/N \rangle)$ translation of Proposition 5.1(ii) but explicitly wrote *"We have not carried out the translation, including the distribution relations and the normalization of $k$, and do not claim this statement."*

## 2. Original Breakthrough Built in Contribution #26 (`OPP-2026-11-30-34`)

Location: `contributions/2026-11-30_nonabelian-cm-drb-mt-koblitz-ogus/`

1. **Exact Non-Abelian Left-Equivariant Weight Bookkeeping & Division-Algebra Criterion (Theorem 1):** Proves $w([\tau]_\Psi) = \mathbf{1}_{\tau\Psi^{-1}}$ is always a CM type (centrality of $c$) and strictly **left $G$-equivariant** (0-axiom Lean 4.36.0 proofs on arbitrary `CMGroup G`), proving $\mathbb{Q}[G]^-$ is multiplicity-free as a left $\mathbb{Q}[G]$-module **iff** it is a direct product of division algebras $\prod D_i$, extending $\GdRB(B) = \MT(B)$ to all such non-abelian CM fields satisfying Non-Abelian Lemma C.
2. **Infinite Non-Abelian Families $\mathrm{Dic}_n \times C_2^a$ & $Q_{2^k} \times C_2^a$ (Theorem 2):** Proves $\GdRB(B) = \MT(B)$ unconditionally for EVERY dicyclic / binary dihedral CM group $\mathrm{Dic}_n \times C_2^a$ ($n \ge 2, a \ge 0$, including ALL generalized quaternion groups $Q_{2^k}$!) via totally-definite quaternion division algebras over totally real cyclotomic subfields, exact Ramanujan-sum central idempotents $e_s$, and explicit $\{0, \pm 1\}$ constructors $x_t$.
3. **Sharp Arithmetic Hasse-Invariant Classification of Hamiltonian Amitsur Groups & Explicit Splitting Obstructions (Theorem 3):**
   - $Q_8 \times C_2^a \times A_{\mathrm{odd}}$ is multiplicity-free **iff** $\operatorname{ord}_p(2)$ is **odd** for every prime $p \mid |A_{\mathrm{odd}}|$ ($p \in \{7, 23, 31, 47, 71, 73, 79, 89, 103, 127, \dots\}$), yielding $\GdRB(B) = \MT(B)$ for all such groups (e.g. $Q_8 \times C_7$)!
   - For ALL $k \ge 4$ and ANY odd prime $p$, $Q_{2^k} \times C_p$ **splits** by Hilbert reciprocity (even real degree $2^{k-3}$)!
   - Explicit 0-axiom Lean 4.36.0 zero-divisors certifying splitting of $D_8$, $Q_8 \times C_3$, and $Q_{16} \times C_7$.
4. **Complete Bidirectional Koblitz–Ogus Gamma-Monomial Equivalence (Theorem 4):** Settles Remark 5.2 in 6 lines with zero distribution relations via the exact $\operatorname{Gal}(\mathbb{Q}(\mu_N)/\mathbb{Q})$-equivariant telescoping identity $2N[r] = 2r\rho(1) + \sum_{j=1}^{N-2} 2c_j(e_r)\beta(1, j)$ (`koblitz_ogus_gamma_beta_universal` in Lean 4.36.0).

## 3. Verification Status

- **Python (`verify_nonabelian_cm_drb.py`):** `OVERALL: ALL PASS` (`python -W error`, AST zero-float `0/0/0`, SHA-256 `7d427d81c2b4f950`, 38 dicyclic factors + 5,322 Koblitz–Ogus identities).
- **Lean 4.36.0 (`NonAbelianCMdRB.lean`):** `EXIT 0` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 11 theorems / 8 zero-axiom).

## 4. Next Queued Targets (Sweep #21 — Last Remaining `OPP-19` Link!)

- `OPP-2026-11-30-19` **FINAL** remaining link `https://hexagonmath.org/2611.01223v1` (Sun's Conjecture primitive-product circular permutations over $\mathbb{F}_q$ — already downloaded in `arxiv_tmp/hex_2611.01223v1/src/main.tex`! Attacking arbitrary nonzero shifts $a_0 \in \mathbb{F}_q^*$ beyond $\pm 1$!).
- Plus 5-hour lightweight `airr.science` QA due at `>= 19:03:28Z` (`20:03 CET`).
