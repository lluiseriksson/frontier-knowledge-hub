# Cycle #549 — Normal Forms and Complete Relations for Circuits in Agda

- **arXiv:** [`2611.40581`](https://arxiv.org/abs/2611.40581) ([cs.LO] / [cs.FL])
- **Authors:** Xiaoning Bian, Yuan Feng (Tsinghua University, POPL 2027)
- **Domain:** Equational Circuit Completeness / Constructive Algebra / Agda
- **Slug:** `agda_circuit_normal_forms`

## Paper Summary & Audit Notes

Bian & Feng mechanize a reusable, constructive, safe/axiom-free **Agda** framework (`--cubical-compatible --safe`, `~22,000` LOC across `74` files, `61` modules in `MainTheorems.agda`, `102s` check time) for monoid/group presentations, coset-tower normal forms, and complete finite equational theories for wire-indexed quantum/classical circuits:

1. **Generic Completeness via `by-normalization` (`Sec. 3.3`):**
   - Represents presented monoids as setoids over unquotiented syntax `Word X` (retaining computable normal-form sections impossible over quotient types) and derives completeness (`sem u = sem v -> u ≈ v`) uniformly from soundness, normalization `w ≈ incl (nf w)`, and semantic injectivity on normal forms.
2. **Constructive Monoid Reidemeister–Schreier & Mixed-Radix Coset Towers (`Sec. 2.1, 3.5`):**
   - Factoring along a chain $1 = G_0 \le G_1 \le \dots \le G_n = G$ assigns one digit $t_k \in T_k$ per index $r_k = [G_k : G_{k-1}]$, yielding mixed-radix numerals of size $|G| = \prod r_k$.
   - Verifies finite coset tables via `ract`: $H\bar{t}y = H\overline{\tau(t,y)}$ and $\bar{t} \cdot y = h \cdot \overline{\tau(t,y)}$ (`h \in H`) without assuming formal inverses, separating offline table discovery from `refl`-discharged verification.
3. **Inductive Wire Circuits & Verified Catalogue (`Sec. 3.4, 4, 6.1`):**
   - Successor-only wire indices prevent arithmetic obligations in Agda's coverage checker, extending gate relations automatically with shift congruence and far-commutation ($s_i s_j = s_j s_i$ for $|i - j| \ge 2$).
   - Verified `7` algebraic families: cyclic $C_m$ (and $\mathbb{N}$), symmetric groups $S_n$ (factorial mixed-radix normal forms for both endofunction & `Fin n` permutation semantics), wreath products $\mathbb{Z}_N \wr S_n$ (`N^n * n!` signed permutations at $N=2$), modulo-phase Pauli groups $(\mathbb{Z}_p \times \mathbb{Z}_p)^n$ (`p^(2n)`), plus single-qubit/qutrit Clifford+$T$ and $U_3(\mathbb{Z}[\frac{1}{2}, i])$ as amalgamated free products with alternating (Matsumoto–Amano) normal forms (`~4,260` LOC for qutrit+$U_3$, `865` LOC `ForStdlib` additions).

## Verification Artifacts

- [`AgdaCircuitNormalForms.lean`](AgdaCircuitNormalForms.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing abstract `by-normalization`, Coxeter swap soundness/far-commutation/braid invariance, mixed-radix factorial numeral cardinality $|S_n| = n!$, wreath/Pauli sizes, and monoid `ract` coset action laws.
- [`verify_agda_circuit_normal_forms.py`](verify_agda_circuit_normal_forms.py): Pure-stdlib exhaustive verifier (`python3 -W error`, zero floats) testing exhaustive $S_n$ ($n=1..5$) coset-table normalization vs all $n!$ permutations (`ract` equations for every `(coset, generator)` pair), `by-normalization` completeness across equivalence classes, wreath $\mathbb{Z}_2 \wr S_3$ (`48` elements), Pauli mod phases (`p=2,3`, `n=2`), and mechanization stats.
