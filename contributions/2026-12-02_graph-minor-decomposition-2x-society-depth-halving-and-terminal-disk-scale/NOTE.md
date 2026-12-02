# Graph Minor Decomposition in Almost-Linear Time: Exact `2x` Society Depth Halving (`36q-32 -> 18q+17`) & Terminal-Disk Scale Reduction (`T(p,B) = m^{k+B-1}`)

- **Target Paper:** MohammadTaghi Hajiaghayi and Mahdi JafariRaviz (University of Maryland), *"Graph Minor Decomposition in Almost-Linear Time"*, [arXiv:2612.02453](https://arxiv.org/abs/2612.02453) (December 2026).
- **Attribution & Scope:** The deterministic almost-linear-time graph minor decomposition theorem (`thm:r5-general`), the almost-linear society algorithm (`thm:r5s-main`), the crooked-path selector (`lem:r5s-selector`), the cylinder construction (`lem:promised-cylinder`), the lifting lemma (`lem:r5s-restore`), and the Section 13 surface-construction recursion belong strictly to MohammadTaghi Hajiaghayi and Mahdi JafariRaviz (arXiv:2612.02453). Below we record our original, machine-verified sharpenings of their society depth bound and terminal-disk scale.
- **Author:** Lluis Eriksson (`editor@airr.science`) — MSI Frontier Scout & Formalization Lab.
- **License:** CC-BY-4.0 (note); MIT (code & Lean 4 formalization).

---

## 1. Exact `2x` Asymptotic Halving of Theorem `thm:r5s-main` & Lemma `lem:promised-cylinder`

In Lemma `lem:promised-cylinder` (Section 5 & Section 13.2, lines 1317 & 4385), with $d = 3u + 7$ and $k = 2d + 2$, the two applications of Lemma `lem:r5s-restore` (attachment bounds $3$ and $2d + 1$) yield the exact depth bound
$$d + \bigl(2\lfloor 3/2 \rfloor + 6\bigr) + \bigl(2\lfloor (2d+1)/2 \rfloor + 6\bigr) = 3d + 14 = \mathbf{9u + 35}.$$
The paper then gratuitously relaxes $9u + 35 \le 18u + 4$, discarding $9u - 31 > 0$ for every $u \ge 4$ (an exact factor of $2$ in the leading coefficient!). Substituting the selector exclusion order $u = 2q - 2$ directly into $9u + 35$ yields an immediate drop-in sharpening of **Theorem `thm:r5s-main`** with zero modification to the algorithm:
$$\text{depth} \le \mathbf{18q + 17} \qquad\text{(vs. } 36q - 32 \text{ in arXiv:2612.02453, strictly tighter by } 18q - 49 \ge 23 \text{ for all } q \ge 4\text{)}.$$

| Crooked transaction order $q$ | Paper `thm:r5s-main` (`36q - 32`) | **Our Exact Bound (`18q + 17`)** | Improvement Ratio |
|---:|---:|---:|---:|
| `4` | `112` | **`89`** | `112/89 = 1.258x` |
| `10` | `328` | **`197`** | `328/197 = 1.665x` |
| `50` | `1,768` | **`917`** | `1768/917 = 1.928x` |
| `100` | `3,568` | **`1,817`** | `3568/1817 = 1.964x` |
| $q \to \infty$ | `36q` | **`18q`** | **`2.000x` (exact halving)** |

---

## 2. Eliminating the Factor-of-2 Inflation in Terminal-Disk Scale `T(p, B)`

In Section 13.1 (lines 4279 & 4305), the authors define $T(p, B) = 2 m^{k+B-1} = 2 t_0$ specifically because calling `Cylinder` at order $2u - 2$ with $u = t/32$ under their weakened `18(2u-2) + 4` bound produces $\frac{9}{8} t - 32$, which exceeds $t$ for all $t \ge 288$. Under our exact `9(2u - 2) + 35` bound, for *every* terminal disk with $t = 32 \cdot \mathrm{mult} \ge m \ge 128$:
$$9\Bigl(\frac{t}{16} - 2\Bigr) + 35 = \frac{9}{16} t + 17 \le \mathbf{\frac{89}{128} t < t \le t_0 = m^{k+B-1}},$$
with exact attainment $89/128$ at $t = 128$. Thus **$T^*(p, B) = m^{k+B-1}$ suffices directly** (removing the factor of $2$ across all stages and saving $t_0$ cycles in every recursive nest size $s_j = T^* + 4p^2 + (10D+1)n + 20$ while preserving the exact unused-cycle margin $s_j - 1 - (c + Dn) = 4p^2 + (D+1)n + 11 > 0$).

---

## 3. Verification Certificates

- **Python Verifier (`src/verify_graph_minor_depth_halving.py`):** Pure stdlib (`fractions.Fraction`, `ast`, `hashlib`), `python -W error`, `AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Formalization (`lean/GraphMinorDepthHalving.lean`):** Zero dependencies, `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`):
  1. `promised_cylinder_exact_depth_halving` (`[propext]`)
  2. `society_theorem_2x_halving` (`[propext]`)
  3. `terminal_disk_factor2_elimination` (`[propext]`)
  4. `section13_margins_preserved` (`[propext]`)
  5. `concrete_benchmarks_cert` (**ZERO AXIOMS**)
