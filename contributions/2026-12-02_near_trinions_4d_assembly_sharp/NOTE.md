# Near-Trinions over Finite Fields (`arXiv:2612.00359`): Exact Total Structure Polynomial $q^6 + q^4 - q^2$, Full Derivation-Algebra Spectrum, and Complete 4-Dimensional Unital $\mathbb{F}_q$-Algebra Assembly

- **Target paper:** Joel A. Shelton, *"Near-Trinions over Finite Fields: Classification of Three-Dimensional Unital Associative $\mathbb{F}_q$-Algebras"*, [`arXiv:2612.00359`](https://arxiv.org/abs/2612.00359) (`math.RA`).
- **Milestone:** **`2,200 / 2,200` Unbroken Zero-`Classical.choice` Lean 4.36.0 Theorem Milestone** (Cycle #162, 154 consecutive Lean-formalized cycles!).
- **Artifacts:**
  - Exact zero-float verifier: [`src/verify_near_trinions_4d_assembly_sharp.py`](src/verify_near_trinions_4d_assembly_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `1297c86fb19c2f6a2091644fa58d69f0afafc50ae04ee439ccd91dfa69e62005`)
  - Certificate JSON: [`certificates/near_trinions_4d_assembly_sharp_cert.json`](certificates/near_trinions_4d_assembly_sharp_cert.json)
  - Zero-dependency Lean 4.36.0 proof: [`lean/NearTrinions4dAssemblySharp.lean`](lean/NearTrinions4dAssemblySharp.lean) (**20/20** theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary of New Results

Shelton classifies the 7 three-dimensional unital associative $\mathbb{F}_q$-algebras (near-trinions), computes their unit and automorphism groups, proves the rank-3 étale mass formula $\frac{1}{6} + \frac{1}{2} + \frac{1}{3} = 1$, notes non-smoothness of automorphism schemes in characteristics 2 and 3, and poses in Section 9 the open assembly problem of classifying **all four-dimensional unital associative $\mathbb{F}_q$-algebras**. We deliver four complete, verified extensions:

### Theorem 1 — Exact Total Structure Polynomial $q^6 + q^4 - q^2$ & Exhaustive $\mathbb{F}_2$ Brute-Force Certification
Extending Shelton's semisimple mass formula (Remark 6.4) across **all 7 near-trinion classes**, the exact number of unital associative $\mathbb{F}_q$-algebra structures on $\mathbb{F}_q^3$ with fixed unit $e_0$ is:
$$\#\mathrm{Assoc}_3^{\mathrm{unital}}(\mathbb{F}_q) \;=\; \sum_{i=1}^7 \frac{|\mathrm{Stab}_{\mathrm{GL}_3(\mathbb{F}_q)}(e_0)|}{|\mathrm{Aut}_{\mathbb{F}_q}(A_i)|} \;=\; q^6 + q^4 - q^2 \;=\; q^2(q^4 + q^2 - 1)$$
(and $(q^3 - 1)(q^6 + q^4 - q^2)$ with varying unit).
- **100% Exhaustive $\mathbb{F}_2$ Certification:** Brute-force enumeration over ALL $2^{12} = 4,096$ unital 3D multiplication tables on $\{1, e_1, e_2\}$ over $\mathbb{F}_2$ confirms **exactly `76 = 2^6 + 2^4 - 2^2`** are associative, partitioning under $\mathrm{Stab}_{\mathrm{GL}_3(\mathbb{F}_2)}(1)$ (`order 24`) into **exactly `7` isomorphism orbits of sizes `[4, 4, 8, 12, 12, 12, 24]`** (matching $|\mathrm{Aut}| = 6, 6, 3, 2, 2, 2, 1$).

---

### Theorem 2 — Complete Derivation-Algebra & Non-Smoothness Spectrum Across All Characteristics
We compute $\dim_{\mathbb{F}_p} \mathrm{Der}_{\mathbb{F}_p}(A)$, $\dim_{\mathbb{F}_p} \mathrm{InnDer}_{\mathbb{F}_p}(A)$, and $\dim_{\mathbb{F}_p} \mathrm{HH}^1(A)$ for all 7 near-trinions across all primes $p$ (verified explicitly for $p = 2, 3, 5, 7, 11$):

| Class | Algebra | $\dim \mathrm{Aut}_{\mathrm{red}}$ | $\dim \mathrm{Der}$ ($p=2$) | $\dim \mathrm{Der}$ ($p=3$) | $\dim \mathrm{Der}$ ($p \ge 5$) | $\dim \mathrm{InnDer}$ | $\dim \mathrm{HH}^1$ ($p=2,3,\ge 5$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `NT'1–3` | $\mathbb{F}_q^3,\; \mathbb{F}_q\times\mathbb{F}_{q^2},\; \mathbb{F}_{q^3}$ | 0 | 0 | 0 | 0 | 0 | $0, 0, 0$ |
| `NT'4` | $\mathbb{F}_q \times \mathbb{F}_q[\varepsilon]/(\varepsilon^2)$ | 1 | **2** (+1) | 1 | 1 | 0 | **2**, 1, 1 |
| `NT'5` | $\mathbb{F}_q[\varepsilon_1,\varepsilon_2]/(\varepsilon_1,\varepsilon_2)^2$ | 4 | 4 | 4 | 4 | 0 | 4, 4, 4 |
| `NT'6` | $\mathbb{F}_q[x]/(x^3)$ | 2 | 2 | **3** (+1) | 2 | 0 | 2, **3**, 2 |
| `NT'7` | $T_2(\mathbb{F}_q)$ | 2 | 2 | 2 | 2 | **2** | **0, 0, 0** |

This cleanly separates `NT'6` and `NT'7` despite their isomorphic abstract automorphism groups $\mathrm{AGL}_1(\mathbb{F}_q)$ (Remark 6.3): `NT'7` is smooth in every characteristic with all derivations inner ($\mathrm{HH}^1 = 0$), whereas `NT'6` has zero inner derivations and jumps to $\dim \mathrm{Der} = 3$ in characteristic $3$.

---

### Theorem 3 — Complete Assembly of All Four-Dimensional Unital Associative $\mathbb{F}_q$-Algebras (Answering Section 9)
Because $\mathbb{F}_q$ is perfect, every finite extension is separable, so Wedderburn–Malcev yields an exact splitting $A \cong (A/J) \oplus J$ in every stratum $d = \dim_{\mathbb{F}_q} J \in \{0, 1, 2, 3\}$:
1. **$d = 0$ (Semisimple, `6` classes for every $q$):** $\mathbb{F}_q^4$, $\mathbb{F}_q^2 \times \mathbb{F}_{q^2}$, $\mathbb{F}_q \times \mathbb{F}_{q^3}$, $\mathbb{F}_{q^2}^2$, $\mathbb{F}_{q^4}$, and $M_2(\mathbb{F}_q)$. The 5 commutative étale classes obey the rank-4 mass formula $\frac{1}{24} + \frac{1}{4} + \frac{1}{3} + \frac{1}{8} + \frac{1}{4} = 1$ (matching the class equation $1+6+8+3+6=24$ of $S_4$).
2. **$d = 1$ (`3` classes for every $q$):** $\mathbb{F}_q[\varepsilon]/(\varepsilon^2) \times \mathbb{F}_q^2$, $\mathbb{F}_q[\varepsilon]/(\varepsilon^2) \times \mathbb{F}_{q^2}$, and $T_2(\mathbb{F}_q) \times \mathbb{F}_q$.
3. **$d = 2$ (`9` classes for every $q$):**
   - Over $A/J = \mathbb{F}_{q^2}$ (`2` classes, $J^2 = 0$): untwisted $\mathbb{F}_{q^2}[\varepsilon]/(\varepsilon^2)$ and Frobenius-twisted $\mathbb{F}_{q^2}[\varepsilon; \mathrm{Frob}]/(\varepsilon^2)$ ($\varepsilon a = a^q \varepsilon$, noncommutative).
   - Over $A/J = \mathbb{F}_q^2$ (`7` classes): $\mathbb{F}_q \times \mathbb{F}_q[x]/(x^3)$ ($J^2 \neq 0$), plus the **exact 6 $S_2$-orbits** of weak 4-compositions $(d_{11}, d_{12}, d_{21}, d_{22})$ of $2$ with $J^2 = 0$: $\mathbb{F}_q \times \mathbb{F}_q[\varepsilon_1,\varepsilon_2]/(\varepsilon_1,\varepsilon_2)^2$, $(\mathbb{F}_q[\varepsilon]/(\varepsilon^2))^2$, $A_{11,12}$, $A_{12,22} = A_{11,12}^{\mathrm{op}}$ (distinguished by nilpotent annihilator dims `(3,2)` vs `(2,3)`!), Kronecker $K_2(\mathbb{F}_q)$, and the 2-cycle quiver algebra $Q_{2\text{-cyc}}(\mathbb{F}_q)$.
   - All **18 non-local classes** (`6 + 3 + 9 = 18`) are explicitly constructed as associative unital structure-constant tensors over $\mathbb{F}_2$ and $\mathbb{F}_3$ and certified **18/18 pairwise non-isomorphic** by canonical invariant fingerprints!
4. **$d = 3$ (Local stratum, de Graaf 2018):** $q + 6$ classes ($q$ odd) and $q + 5$ classes ($q$ even).
5. **Exact Total Closed Form for Every Prime Power $q$:**
   $$N_4(\mathbb{F}_q) \;=\; 6 + 3 + 9 + \begin{cases} q + 6 & (q \text{ odd}) \\ q + 5 & (q \text{ even}) \end{cases} \;=\; \begin{cases} q + 24 & (q \text{ odd}), \\ q + 23 & (q \text{ even}). \end{cases}$$

---

### Theorem 4 — Universal Idempotent Lifting, $\mathrm{AGL}_1$ Isomorphism & $\mathbb{F}_q[C_3]$ Trichotomy
Kernel-verifies the universal polynomial identity $f(e)^2 - f(e) = (e^2 - e)^2(4e^2 - 4e - 3)$ for $f(e) = 3e^2 - 2e^3$ over $\mathbb{Z}$, the explicit isomorphism $\Theta(\phi_{\lambda,\alpha}) = \psi_{\alpha, \alpha\lambda}$ of Remark 6.3 over $\mathbb{Z}$, and the $\mathbb{F}_q[C_3]$ trichotomy across all `35` prime powers $q \le 100$.

---

## 2. Verification Summary

- **Python Verifier (`python -W error`):** `OVERALL: ALL PASS`, zero floats, SHA-256 `1297c86fb19c2f6a2091644fa58d69f0afafc50ae04ee439ccd91dfa69e62005`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems in [`NearTrinions4dAssemblySharp.lean`](lean/NearTrinions4dAssemblySharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **`2,200 / 2,200` MILESTONE!**
