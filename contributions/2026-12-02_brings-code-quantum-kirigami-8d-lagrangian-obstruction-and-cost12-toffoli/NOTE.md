# Bring's `[[30,8,3]]` Quantum Kirigami: Exact 8D Lagrangian Obstruction, `h^2 = I` Elimination & Cost-12 Toffoli Compilation

- **Target Paper:** Natalie C. Brown, Elijah Durso-Sabina, David T. Stephen, Esha Swaroop, Simon Burton, Cameron Foltz, Kartik Singhal, Jim Walker, Neal Erickson, Jake Arkinstall, Bruce Evans, Kyle Hoffman, Joan Dreiling, Michael Mills, Annie Park, Adam Reed, Richard Morrison, Isobel Hooper, Chester Wringe, Will Angenent, Justin G. Lietz, Muyuan Li, Ben Howe, Alex Chernoguzov, and Andrew C. Potter (Quantinuum & NVIDIA), *"Real-time decoding of quantum kirigami for fast computation with a high-rate code"*, [arXiv:2612.02257](https://arxiv.org/abs/2612.02257) (December 2026).
- **Attribution & Scope:** Bring's `[[30,8,3]]` CSS code layout, the native automorphism/fold-transversal gate set $\{\sigma_a, \sigma_b, \sigma_c, \sigma_H, \sigma_S\}$, reduced-adapter surgery to the `[[7,1,3]]` Steane block, Pauli-steering compilation, the weight-8 rotation and Toffoli experiments on Quantinuum Helios + NVIDIA GPU real-time BP+OSD decoding, and Tables 1–3 belong strictly to the authors of arXiv:2612.02257. Below we record our original, machine-verified structural theorem on pure-origami non-universality, our exact normal-form elimination of three redundant `h h = I` pairs in Eq. `eq:toffoli-gate-sequence`, and our strictly cheaper Cost-12 `Toff(1,2->0)` compilation on the same three logical qubits `{0,1,2}`.
- **Author:** Lluis Eriksson (`editor@airr.science`) — MSI Frontier Scout & Formalization Lab.
- **License:** CC-BY-4.0 (note); MIT (code & Lean 4 formalization).

---

## 1. Exact Algebraic Obstruction to Pure-Origami Clifford Universality

In Section 1 of arXiv:2612.02257, the authors remark that native origami gates need not generate the full logical Clifford group on Bring's code, and in Appendix `app:steering` verify by BFS that adding reduced-adapter surgery $S_4$ yields all $65{,}535$ nontrivial 8-qubit Paulis in $r_{\max} = 6$ layers (mean $\sim 3.9$).

### Theorem 1 (8-Dimensional Lagrangian Stabilizer Obstruction `L_8` & Exact 4-Orbit Decomposition)
1. **Invariant Lagrangian Subspace:** The entire pure-origami Clifford group $\mathcal{G}_{\mathrm{orig}} = \langle \sigma_a, \sigma_b, \sigma_c, \sigma_H, \sigma_S \rangle \le \mathrm{Sp}(16, \mathbb{F}_2)$ preserves a **unique 8-dimensional Lagrangian (maximal isotropic, $L_8 = L_8^\perp$) stabilizer subspace** $L_8 \subset \mathbb{F}_2^{16}$, spanned by:
   $$\{X_0 X_4,\; Z_0 Z_4,\; X_2 X_3,\; Z_2 Z_3,\; X_1 X_6,\; X_1 X_5 X_7,\; Z_1 Z_5 Z_6,\; Z_5 Z_7\}.$$
   (Physically, every pure-origami gate preserves an 8-qubit CSS stabilizer state consisting of Bell pairs on `(0,4)` and `(2,3)` plus a 4-qubit CSS state on `{1,5,6,7}` up to Pauli frame!)
2. **Exact 4-Orbit Partition:** Pure origami partitions $\mathbb{F}_2^{16} \setminus \{0\}$ into **exactly 4 orbits** of sizes
   $$255 + 510 + 32{,}130 + 32{,}640 = 65{,}535 \qquad\bigl(= (1 + 2 + 126 + 128) \cdot (2^8 - 1)\bigr).$$
   In particular, the $\bar Z_4$-orbit under pure origami has exact size **`32,130`** (`[40, 160, 1120, 7520, 15890, 6870, 530]`), leaving **`33,405 / 65,535` (`50.97%`)** of all logical Paulis algebraically unreachable.
3. **Minimal Surgery Breaking:** The single reduced-adapter surgery gate $S_4$ breaks $L_8$ on **exactly one basis vector** ($X_0 X_4 \mapsto X_0 Y_4 \notin L_8$), collapsing all four orbits into the transitive 65,535-Pauli orbit with exact Kirigami layer profile **`[40, 160, 1120, 12260, 44910, 7015, 30]`** and exact rational mean steering cost **`50,815 / 13,107` ($\approx 3.876936$)**.

---

## 2. Index-2 Normality `G_abc <| G_F` & Redundancy Elimination in Published `Toff(0,1->2)`

Because $|G_{abc}| = 120$ and $|G_F| = |\langle \sigma_a, \sigma_b, \sigma_c, \sigma_H \rangle| = 240$, the automorphism group $G_{abc}$ is an **index-2 normal subgroup** of $G_F$ ($\sigma_H G_{abc} = G_{abc} \sigma_H$). Consequently, every element of $G_F$ admits a signed normal form containing **at most one $\sigma_H$ gate**.
- Inspecting Quantinuum's published hardware Toffoli sequence `eq:toffoli-gate-sequence` (lines 1603–1619 of arXiv:2612.02257) reveals **three literal `h h = I` identity cancellations** (lines 1608, 1611, 1613) and 54 redundant automorphisms!
- Applying exact signed $G_F$ normal-form reduction to `eq:toffoli-gate-sequence` (preserving all 7 signed axes of `Toff(0,1->2)` and exact `C_final = I`) immediately reduces:
  - Automorphisms: `186 -> 132` (`-29.0%`),
  - $\sigma_H$ gates: `20 -> 14` (`-30.0%`),
  - Steering full syndrome rounds: `27 -> 21` (simply deleting the 3 `h h = I` pairs: **`-660` CNOTs, `-12.1%`**) and down to `16` conservative / `14` paired rounds (**`-1,210` / `-1,430` CNOTs**).

---

## 3. Strictly Cheaper Cost-12 `Toff(1,2->0)` on the Exact Same Three Logical Qubits `{0,1,2}`

Evaluating all 168 ordered logical Toffoli triples `(c0, c1 -> t)` on Bring's code reveals 8 triples (including `(1, 2 -> 0)` on the **exact same three qubits `{0,1,2}`**!) with individual axis cost sum `11` (`[0,0,0,3,3,3,2]`) vs. `12` (`[0,0,0,3,3,3,3]`) for `(0, 1 -> 2)`. Via Euler-tour tree search in the coset graph $\langle G_F, \sigma_S, S_4 \rangle / G_F$, we construct and certify an explicit signed **Cost-12 `Toff(1,2->0)`** circuit returning to exact identity `C_final = I`:

| Metric (at $k$ conditional corrections) | Published `Toff(0,1->2)` | `G_F`-Reduced `Toff(0,1->2)` | **Our Cost-12 `Toff(1,2->0)`** |
|---|---:|---:|---:|
| Steering cost ($n_{\sigma_S} + n_{S_4}$) | `14` (`12 + 2`) | `14` (`12 + 2`) | **`12` (`10 + 2`, `-14.3%`)** |
| Fold CZ gates (`12` per $\sigma_S$) | `144` | `144` | **`120` (`-16.7%`)** |
| Automorphism gates (`a, b, c`) | `186` | `132` (`-29.0%`) | **`78` (`-58.1%`)** |
| SWAP-transversal $\sigma_H$ gates | `20` | `14` (`-30.0%`) | **`12` (`-40.0%`)** |
| Steering full rounds (cons. / paired) | `27` | `21` (`h^2` del.) / `16` / `14` | **`15` / `13`** |
| Circuit CNOTs (`eq:cnot-count`) | `5,447 + 256k` | `4,787 + 256k` (`-660`) | **`4,127 + 256k` (`-1,320`, `-24.2%`) / `3,907 + 256k` (`-1,540`, `-28.3%`)** |

---

## 4. Verification Certificates

- **Python Verifier (`src/verify_brings_kirigami_sharp.py`):** Pure stdlib (`collections`, `fractions.Fraction`, `ast`, `hashlib`), `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: eeb83d07fca7fed7`, `OVERALL: ALL PASS`. Independently audits all 22 CSS stabilizers + exact distance $d = 3$ + 16 logicals, the 8D Lagrangian $L_8$, all 4 pure-origami orbits, the full 65,535 Kirigami BFS, and exact signed execution of all three Toffoli sequences.
- **Lean 4.36.0 Formalization (`lean/BringsKirigamiSharp.lean`):** Zero dependencies, `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`):
  1. `brings_native_symplectic_and_involution_cert` (**ZERO AXIOMS**)
  2. `pure_origami_lagrangian_obstruction_cert` (**ZERO AXIOMS**)
  3. `origami_orbit_and_kirigami_mean_cert` (**ZERO AXIOMS**)
  4. `toffoli_cost12_exact_signed_cert` (**ZERO AXIOMS**)
  5. `cnot_savings_universal` (`[propext]`)
