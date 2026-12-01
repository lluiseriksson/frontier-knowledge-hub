# Conceptual CRT Proof of Williams's Witt Invariant Formula, Uniqueness of the Eta-Power Weil Subrepresentation, and Prime-Power Iff Characterization of $\varepsilon_{c,d}$ Multiplicativity

- **Target paper:** Clayton Williams, *"Kloosterman Sums for Powers of the Eta Multiplier through the Weil Representation"* (`arXiv:2611.38576`).
- **Date:** `2026-12-01`
- **Verification stack:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Z}[\zeta_{24}]$ Python verifier: `src/verify_eta_weil_kloosterman_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `bc5cbc6057ca809ca0fd5ea234095fb15bb5dde52f76966f54d43838920684d2`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/EtaWeilKloostermanSharp.lean` (`9/9` theorems compiled with `-DwarningAsError=true`, `EXIT 0`, `6.53s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all `9/9` theorems, with `2/9` — the exact $\mathbb{Z}[\zeta_{24}]$ Witt invariant, Milgram signature, and $S$-eigenvector kernel certificates across all 8 residues $r \in (\mathbb{Z}/24\mathbb{Z})^\times$ — depending on **literally 0 axioms**).

---

## Executive Summary

Williams (`arXiv:2611.38576`) expresses odd powers $\nu_\eta^r$ ($(r, 6) = 1$, $1 \le r \le 23$) of Dedekind's eta multiplier inside the 12-dimensional Weil representation $\rho_{\mathfrak{D}_r}$ attached to the finite quadratic module $\mathfrak{D}_r = (\frac{1}{12}\mathbb{Z}/\mathbb{Z}, \alpha \mapsto 6r\alpha^2)$, proving a Shintani-type matrix coefficient formula (`Theorem 1.2`) and a Kohnen–Zagier-type identity linking twisted quadratic Weyl sums to eta-multiplier Kloosterman sums (`Theorem 1.1`).

In this note we prove and formally verify **four unconditional structural results and exact zero-float cyclotomic certificates** strengthening `arXiv:2611.38576`:

1. **Theorem 1 (Conceptual CRT Proof & 0-Axiom $\mathbb{Z}[\zeta_{24}]$ Certification of Williams's Unproved Witt Invariant Formula `eqn: witt-r` + Exact Milgram Signatures):**
   - Williams leaves the Witt invariant identity $\left(\frac{12}{r}\right)\sigma_W(\mathfrak{D}_r) = \sqrt{-i}^{\,r}$ (`eqn: witt-r`, §2.1) unproved ("can be verified with symbolic computation").
   - We prove it conceptually for **all** integers $r$ with $(r, 6) = 1$ via the exact Chinese Remainder Theorem orthogonal splitting
     $$\mathfrak{D}_r \;\cong\; \underline{A}_4^{(3r)} \oplus \underline{A}_3^{(2r)}, \qquad r(3u + 4v)^2 - (9ru^2 + 16rv^2) = 24 r u v \equiv 0 \pmod{24},$$
     where the 2-adic Gauss sum collapses identically on $u \in \{0, 2\}$ ($1 + e(-3r/2) = 0$) leaving $e(-3r/8)$, the 3-adic Gauss sum evaluates to $\left(\frac{r}{3}\right) i = \left(\frac{r}{3}\right) e(2/8)$, and quadratic reciprocity $\left(\frac{12}{r}\right)\left(\frac{r}{3}\right) = (-1)^{(r-1)/2} = e\bigl(\frac{r-1}{4}\bigr)$ yields
     $$\left(\frac{12}{r}\right)\sigma_W(\mathfrak{D}_r) = e\Bigl(\frac{2(r - 1) + 2 - 3r}{8}\Bigr) = e\Bigl(-\frac{r}{8}\Bigr) = \sqrt{-i}^{\,r}.$$
   - By Milgram's formula, this fixes the exact signature modulo $8$ for all $8$ classes $r \in (\mathbb{Z}/24\mathbb{Z})^\times$:
     $$\operatorname{Sig}(\mathfrak{D}_r) \equiv \begin{cases} r \pmod 8 & \text{if } r \equiv \pm 1 \pmod{12}, \\ r + 4 \pmod 8 & \text{if } r \equiv \pm 5 \pmod{12}, \end{cases}$$
     yielding the periodic sequence $(1, 1, 3, 3, 5, 5, 7, 7) \pmod 8$ across $r \in \{1, 5, 7, 11, 13, 17, 19, 23\}$. Writing $2\sqrt{3} = 2(\zeta_{24}^2 + \zeta_{24}^{-2}) \in \mathbb{Z}[\zeta_{24}]$, both identities are certified across all 8 residues by a **literally 0-axiom** Lean 4 kernel theorem (`witt_and_milgram_all_8_residues_Z_zeta24_cert`).

2. **Theorem 2 (Exact Uniqueness of the 1-Dimensional Eta-Power Subrepresentation $V_{\eta^r} \subset \mathbb{C}[\mathfrak{D}_r]$ & Full Exact $\mathbb{Z}[\zeta_{24}]$ Metaplectic Audit):**
   - For every $(r, 6) = 1$, the 1-dimensional subspace $V_{\eta^r} = \mathbb{C} \cdot v_r$ ($v_r = \mathfrak{e}_{1/12} - \mathfrak{e}_{5/12} - \mathfrak{e}_{7/12} + \mathfrak{e}_{11/12}$) is the **unique** 1-dimensional $\operatorname{Mp}_2(\mathbb{Z})$-subrepresentation of $\rho_{\mathfrak{D}_r}$: the six $T$-eigenspace orbits $\{0\}, \{6\}, \{2,10\}, \{3,9\}, \{4,8\}, \{1,5,7,11\}$ have pairwise distinct eigenvalues $e(r h^2/24)$, the first five contain no $S$-eigenvector, and vanishing of $(Sv)_j$ at $j = 0, 3, 4$ uniquely forces $c_5 = -c_1, c_7 = -c_1, c_{11} = c_1$ (`unique_1d_eta_subrepresentation_coefficients`).
   - Consequently, the orthogonal projection $P_{\eta^r} = \frac{1}{4} v_r v_r^*$ commutes with $\rho_{\mathfrak{D}_r}(\operatorname{Mp}_2(\mathbb{Z}))$, yielding unconditional non-unit vanishing $\sum_{j \bmod 12}\left(\frac{12}{j}\right)\rho_{h/12, j/12}^{(r)}(\tilde\gamma) = 0$ for all $(h, 6) > 1$ and **all** $\gamma \in \operatorname{SL}_2(\mathbb{Z})$.
   - All $8$ rescaled $12 \times 12$ Weil representations pass exact zero-float verification in $\mathbb{Z}[\zeta_{24}]$ of $S^4 = -I$, $(ST)^3 = S^2$, `Theorem 1.2` ($\psi = \rho$ on $T^2 S T^3$, `128/128` entries), and unconditional non-unit vanishing (`64/64` checks), plus a **0-axiom** Lean 4 kernel certificate for the $S$-eigenvector Gauss-sum identity across all $8 \times 12$ pairs (`eta_subrep_S_eigenvector_all_8_residues_Z_zeta24_cert`).

3. **Theorem 3 (Exact Prime-Power Iff Characterization of Williams's $\varepsilon_{c,d}$ Multiplicativity & Universal Composite Breakdown Witness):**
   - Williams's `Proposition 2.12` (`prop: varrho mult`) relies on $\varepsilon_{c_1, d_1}\varepsilon_{c_2, d_2} = \varepsilon_{c_1 c_2, c_1 d_2 + c_2 d_1}$ for $1 \le r \le 23, (r, 6) = 1$ (where every $r > 1$ is prime).
   - We prove the **exact necessary and sufficient condition** for arbitrary odd $r \ge 1$ with $(r, 6) = 1$: coprime multiplicativity of $\varepsilon_{c, d}$ holds for all coprime $(c_1, d_1), (c_2, d_2)$ **if and only if $\omega(r) \le 1$** (i.e., $r = 1$ or $r = p^k$ is a prime power!).
   - *Sufficiency ($\omega(r) \le 1$):* For $r = p^k$ and $(c_1, c_2) = 1$, at most one of $c_1, c_2$ is divisible by $p$; if $p \mid c_1$, then $d = c_1 d_2 + c_2 d_1 \equiv c_2 d_1 \pmod p$ (`prime_power_eps_d_congruence`), so $\left(\frac{6d}{p^k}\right) = \left(\frac{6d}{p}\right)^k = \left(\frac{c_2}{p^k}\right)\left(\frac{6d_1}{p^k}\right)$ (verified across `8,100` tuples including higher prime powers $r \in \{25, 49, 121, 125\}$).
   - *Necessity ($\omega(r) \ge 2$):* Factoring any composite $r = u v$ with $u, v > 1$ and $\gcd(u, v) = 1$, the universal witness $(c_1, d_1) = (u, v)$, $(c_2, d_2) = (v, 1)$ satisfies $(c_1, c_2) = (d_1, c_1) = (d_2, c_2) = 1$, $\varepsilon_{u, v} = \left(\frac{6v}{uv}\right)\varepsilon_r^{-1} = 0$, while $d = u + v^2$ satisfies $\gcd(u + v^2, uv) = 1$ (`composite_eps_breakdown_coprimality`), giving $|\varepsilon_{r, u + v^2}| = 1 \ne 0$ (refuting all `349` composites with $\omega(r) \ge 2$ up to $r \le 2000$, including the first obstruction $r = 35 = 5 \cdot 7$ and the perfect square $r = 1225 = 25 \cdot 49$).

4. **Theorem 4 (Sharpened `Proposition 2.15` Modulo-$48 c_1 c_2$ Phase Identity & `Corollary 2.9` Shift Audit):**
   - For $M = r + 24 k$, the exact identity
     $$M(c_1 N_2 + c_2 N_1)^2 - \bigl[M(c_1^2 N_2^2 + c_2^2 N_1^2) + 2 c_1 c_2 N_1 N_2 r\bigr] = 48 c_1 c_2 (k N_1 N_2)$$
     (`prop215_sharpened_48c1c2_identity`) sharpens Williams's congruence modulo $24 c_1 c_2$ (`Proposition 2.15`, line 791) by an extra factor of $2$ to modulo $48 c_1 c_2$ (`3,024` exact checks), accompanied by exact formalization of the `Corollary 2.9` $p = 2$ parity (`cor29_p2_shift_even_parity`) and $p = 3$ divisibility (`cor29_p3_shift_div3`) shift cancellations (`264` exact checks).

---

## Reproduction

```bash
python contributions/2026-12-01_eta-weil-kloosterman-witt-crt-unique-subrep-and-prime-power-iff/src/verify_eta_weil_kloosterman_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_eta-weil-kloosterman-witt-crt-unique-subrep-and-prime-power-iff/lean/EtaWeilKloostermanSharp.lean
```
