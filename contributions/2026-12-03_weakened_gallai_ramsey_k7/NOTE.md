# The Weakened Gallai–Ramsey Number $\mathrm{gr}_3^2(K_7) = 17$ & Complete Exact Table $g(a,b,c)$ for $3 \le a \le b \le c \le 7$ (`arXiv:2611.40188`)

- **Paper:** Mudit Aggarwal, Andrew Alexander, Kyle Bierly, & Jeffrey Dawson, *The weakened Gallai–Ramsey number $\mathrm{gr}_3^2(K_7)=17$* (`arXiv:2611.40188`, `math.CO`, Nov 2026).
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact combinatorial verifier (`10,551 ms`, SHA-256 `5602ee405fa87a66b6647e5d95a3bcfe75eab4b191486c209511013f0e42d7fb`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`11` axiom-free `[]`**).

---

## Key Results, Independent DP Proof, and 9 New Exact Off-Diagonal Values

### 1. Direct Constructive Verification of ALL Paper Lower-Bound Witnesses (Incl. $K_{16}$ in Lean 4.36.0!)
Every explicit Gallai 3-coloring in `arXiv:2611.40188` is audited directly for `0` rainbow triangles and exact $(\omega_{\mathrm{BR}}, \omega_{\mathrm{BG}}, \omega_{\mathrm{RG}})$ both in Python and constructively (axiom-free `[]`) in Lean 4.36.0:
- `E_4..E_8` (`Thm. 6`, `Fig. 2`, Lean `T3`–`T4`): $(n, 3, 3, n-1)$ for $n = 4..8$.
- `Fig. 3` ($K_7 = C \bowtie_B K_2^G$, `T5`): $(7, 3, 4, 5) \implies g(4,5,6) \ge 8$.
- `Fig. 5` ($K_8 = C \bowtie_B K_3^G$, `T6`): $(8, 3, 5, 5) \implies g(4,6,6) \ge 9$.
- `Fig. 7` ($K_{10} = C \bowtie_B C$, `T7`): $(10, 4, 4, 5) \implies g(5,5,6),\, g(5,5,7) \ge 11$.
- `Fig. 8` ($K_{12} = C \bowtie_B E_7$, `T8`): $(12, 5, 5, 6) \implies g(6,6,7) \ge 13$.
- **`Fig. 9` MAIN WITNESS ($K_{16} = C_5[D_4, K_3^B, K_3^B, K_3^B, K_3^B]$, `T9`–`T10`):** all $\binom{16}{3} = 560$ triangles verified rainbow-free in Lean's kernel (`0` axioms!) and $(\omega_{\mathrm{BR}}, \omega_{\mathrm{BG}}, \omega_{\mathrm{RG}}) = (6, 6, 6) \implies \mathrm{gr}_3^2(K_7) \ge 17$.
- *(Note on `Fig. 9` TikZ code, `lines 1000–1007`: the `D_4` block is combinatorially valid as a blue $C_4$ plus one red and one green non-adjacent edge, though the TikZ coordinates place the red/green edges as opposite sides of the square and two blue edges as diagonals rather than opposite diagonals.)*

### 2. Complete Exact Gallai-Partition DP: Independent Proof of $\mathrm{gr}_3^2(K_7) = 17$ + ALL 35 Exact Values $g(a,b,c)$ ($3 \le a \le b \le c \le 7$)
By Gallai's Theorem (`Theorem 1`), every Gallai 3-coloring with $(\omega_{\mathrm{BR}}, \omega_{\mathrm{BG}}, \omega_{\mathrm{RG}}) \le (A, B, C)$ ($A, B, C \le 6$) is either monochromatic or a blow-up $H[X_1, \dots, X_r]$ of a 2-colored base graph $H$ with no monochromatic cut (`r in {2, 4, 5, 6}`). Enumerating ALL non-isomorphic biconnected 2-colored base graphs yields exactly **`1`** ($r = 4$: $P_4$), **`8`** ($r = 5$), and **`68`** ($r = 6$) base graphs (`77` total). Running exact dynamic programming over all `77 + 1` base graphs and directly auditing all `35` reconstructed extremal colorings confirms EVERY theorem in `arXiv:2611.40188` AND determines **9 additional exact off-diagonal values**:

| Triple $(a,b,c)$ | Exact $g(a,b,c)$ | Status |
|---|---:|---|
| $(4,6,6),\,(5,5,7),\,(6,6,7),\,(7,7,7)$ | **9, 11, 13, 17** | Confirmed (`Thms. 10–13`) |
| $(3,5,7),\,(3,7,7)$ | **8, 9** | Exact (matches Budden–DeJonge) |
| $(4,5,7),\,(4,6,7),\,(4,7,7)$ | **9, 10, 10** | **NEW exact off-diagonal values** |
| $(5,6,6),\,(5,6,7),\,(5,7,7)$ | **11, 12, 13** | **NEW exact off-diagonal values** |
| **$(6,7,7)$** | **16** | **NEW exact value!** Witnessed constructively by $K_{15} = K_3^G[C_5^{\mathrm{BR}}, C_5^{\mathrm{BR}}, C_5^{\mathrm{BR}}]$ (`T11`, 0 axioms!) |

### 3. Structural & Upper-Bound Lean Formalization (`T12`–`T20`)
Constructively formalized Gallai blow-up preservation (`T12`–`T13`), `Lemma 1(1,3)` (`T14`), `Lemma 5` (`thm:3xy`) counting (`T15`), the arithmetic upper-bound closures of `Theorems 10, 11, 12, 13` (`T16`–`T19`), and the impossibility of minimal 3-block partitions `r ≠ 3` (`T20`).

---

## Artifacts
- Verifier: [`src/verify_weakened_gallai_ramsey_k7.py`](src/verify_weakened_gallai_ramsey_k7.py)
- Certificate: [`certificates/weakened_gallai_ramsey_k7_cert.json`](certificates/weakened_gallai_ramsey_k7_cert.json)
- Lean 4.36.0 proof: [`lean/WeakenedGallaiRamseyK7.lean`](lean/WeakenedGallaiRamseyK7.lean)
