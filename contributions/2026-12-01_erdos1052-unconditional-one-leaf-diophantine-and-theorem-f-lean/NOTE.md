# Unitary Perfect Numbers (Erdős Problem #1052): Unconditional All-Exponent One-Leaf-Root Diophantine Classifications, Elementary Catalan Slice, and First Zero-`Classical.choice` Lean 4 Verification of Hargrave's Theorem F & R2 Mass Gap

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Reference:** Mason Hargrave, *Unitary perfect numbers with nearly squarefree odd part: Lean-verified results (Erdős Problem 1052)*, Zenodo Snapshot v5 (`doi:10.5281/zenodo.24713536`, 1 December 2026).

---

## 1. Executive Summary & Honest Scope

We audited Hargrave's Zenodo v5 archive (`erdos1052-v5.zip`: 41 Lean 4 files, 10,640 lines, confirming `0 sorry`, `0 axiom`, `0 native_decide`, `0 unsafe`) and resolved **five concrete open/unproved items** from Hargrave's exponential-equation dictionary (`STATEMENT.md` §6, `proofs/reduction/PROOFS.txt:67`, `Conjecture TZ(3)`, `TZ(5)`) together with the **first machine-checked Lean 4 verification** of two results marked unrefereed `[paper]` in `proofs/residual/PROOFS.txt` (`Theorem F / Corollary F1` and the `R2` mass gap $x \ge 477$):

1. **Elementary All-Odd Catalan Slice (`catalan_slice_odd_all`) — Simplifying Hargrave's §6 Mihăilescu Citation:**
   In `STATEMENT.md` §6 and `paper/sec-remains.tex`, the empty-forest equation $2^a + 1 = z^v$ ($v \ge 2$) is cited via Mihăilescu's 2004 proof of Catalan's conjecture. We prove in ~50 elementary lines of zero-Mathlib, zero-`Classical.choice` Lean 4 that for **every odd integer** $z \ge 3$ (primality not needed), $a \ge 1$, and $v \ge 2$:
   $$2^a + 1 = z^v \iff (a, z, v) = (3, 3, 2).$$
   *Proof mechanism:* odd $v \ge 3$ yields an odd cofactor $\sum_{i=0}^{v-1} z^i > 1$ dividing $2^a$ (impossible); even $v = 2k$ gives $(z^k - 1)(z^k + 1) = 2^a$, forcing two powers of $2$ differing by $2$, hence $z^k = 3$ and $(a, z, v) = (3, 3, 2)$.

2. **Unconditional Resolution of Hargrave's Unproved §6 One-Leaf-Root Equation (`hargrave_one_leaf_2a_pi3_all`):**
   In `STATEMENT.md` §6 (line 200) and `proofs/reduction/PROOFS.txt` (line 67), the one-leaf-root forest equation for $2^a + 1$ with $\Pi = \{3\}$ was only *computed (not proved) for $a < 600$* ($a \in \{2, 4, 5\}$). We prove **unconditionally for all $a \ge 1$** that for any prime $y \ge 5$ and integers $v, b, c \ge 0$,
   $$2^a + 1 = 3^v y \;\land\; y + 1 = 2^b 3^c \iff (a, v, y, b, c) \in \{(2, 0, 5, 1, 1),\; (4, 0, 17, 1, 2),\; (5, 1, 11, 2, 1)\}.$$
   *Proof mechanism:* $v = 0 \implies 2^{a-1}+1 = 3^c$ (Levi ben Gerson, 1342); $v = 1 \implies 2^{a-2}+1 = 3^{c+1}$ (Levi ben Gerson); $v \ge 2 \implies 9 \mid 2^a+1 \implies a = 3m$ ($m$ odd) $\implies 2^{3m}+1 = (2^m+1)(2^{2m}-2^m+1)$ with $v_3(2^{2m}-2^m+1) = 1$, forcing $2^m+1 = 3^{v-1}$ and $y = (2^{2m}-2^m+1)/3$, whose sole survivor $m = 3$ gives $y = 19$ with $5 \mid (y+1) = 20$ (contradiction).

3. **Unconditional Twin `TZ(3)` One-Leaf-Root Classification (`tz3_three_pow_add_five_eq_two_pow`, `tz3_one_leaf_3e_pi3_all`):**
   For the exponent side $3^e + 1$ of `Conjecture TZ(3)`, we prove unconditionally for **all $e \ge 1$** and odd $y \ge 5$ (primality not even required!):
   $$3^e + 1 = 2^b y \;\land\; y + 1 = 2^c 3^d \iff (e, b, y, c, d) \in \{(2, 1, 5, 1, 1),\; (3, 2, 7, 3, 0)\}.$$
   *Proof mechanism:* even $e \ge 2 \implies b = 1, d = 1, 3^{e-1}+1 = 2^{c+1} \implies e = 2$; odd $e \ge 1 \implies b = 2, d = 0, 3^e + 5 = 2^{c+2}$. For $k = c + 2 \ge 6$, reducing $3^e + 5 = 2^k$ modulo $64$ forces $e \equiv 11 \pmod{16}$, whence $3^e + 5 \equiv 3^{11} + 5 \equiv 12 \pmod{17}$, whereas $2^k \bmod 17 \in \{1, 2, 4, 8, 9, 13, 15, 16\}$ (a 4-line congruence obstruction with $12^8 \equiv -1 \pmod{17}$).

4. **Unconditional `TZ(5)` and $\Pi = \{5\}$ One-Leaf-Root Classifications (`tz5_five_pow_add_three_eq_two_pow`, `tz5_one_leaf_5e_pi5_all`):**
   - For $5^e + 1$ with $\Pi = \{5\}$: $5^e + 1 = 2^b y \land y + 1 = 2^c 5^d$ ($y$ odd prime) holds **only** for $(e, b, y, c, d) = (1, 1, 3, 2, 0)$ (zero solutions with $y \ge 7$). Reducing $5^e + 3 = 2^k$ ($k \ge 8$) modulo $256$ forces $e \equiv 35 \pmod{64}$, whence $5^e + 3 \equiv 519 \pmod{641}$, contradicting $2^k \bmod 641 \in \langle 2 \rangle$ ($519^{64} \equiv 640 \equiv -1 \pmod{641}$ while $2^{64} \equiv 1 \pmod{641}$).
   - For $2^a + 1$ with $\Pi = \{5\}$ (verified in Python + proof): $2^a + 1 = 5^v y \land y + 1 = 2^b 5^c$ ($y \ge 3, y \ne 5$ prime) holds **only** for $(a, v, y, b, c) = (1, 0, 3, 2, 0)$ (zero solutions with $y \ge 7$): $v \ge 2$ dies by the $2^{5m}+1$ cyclotomic split ($m=2 \implies y=41, y+1=42$), and $v = 1$ dies in one line modulo $8$ ($2^{a-1} + 3 = 5^{c+1}$ vs $5^{c+1} \in \{1, 5\} \pmod 8$).

5. **Universal All-Odd-Base Even-Exponent One-Leaf-Root No-Go (`universal_even_exp_one_leaf_nogo`):**
   For **every odd integer** $z \ge 5$ and **every even exponent** $e = 2(m+1) \ge 2$, **no odd integer $y$** (primality not needed) satisfies $z^e + 1 = 2^b y \land y + 1 = 2^c z^d$. (Proof: $z^e \equiv 1 \pmod 8 \implies b = 1$, $z^e + 3 = 2^{c+1} z^d \implies d = 0$ since $3 < z$, and $z^e + 3 \equiv 4 \pmod 8 \implies c = 1 \implies z^e = 1$, impossible.)

6. **First Zero-`Classical.choice` Lean 4 Verification of Hargrave's Unrefereed `[paper]` `Theorem F / Corollary F1` & `R2 Mass Gap 477` (`hargrave_theorem_f_cor_f1`, `hargrave_r2_mass_gap_477`):**
   Formalizes directly in Lean 4 that $X_A X_p X_q = 2$ with $X_A, X_p, X_q > 1$ and $\beta_p \ge 1$ forces $i_p \le 1$ (and symmetrically $j_q \le 1$), and that $\rho(\{3, 5, 7, 19, 31, 223\}) = 2^{18}/131347$ forces every remaining simple prime $x \ge 477$.

### Honest Scope
These theorems completely settle the **1-node (one-leaf-root) forest shape** for $2^a+1$ ($\Pi=\{3\}, \{5\}$), $3^e+1$ ($\Pi=\{3\}$), $5^e+1$ ($\Pi=\{5\}$), and all even $e$ for every odd $z \ge 5$, without Baker–Wüstholz or Mihăilescu. They do **not** settle `Conjecture TZ(3)` or Erdős Problem #1052 for unbounded forest sizes (where uniformity over arbitrarily large forest shapes remains the open hard core).

---

## 2. Verification Summary

- **Python verifier:** `src/verify_erdos1052_one_leaf_and_thm_f.py` (`python -W error`, pure stdlib, AST audit `0/0/0`, `SHA256-16: e8ebc488a78d6fe5`, `0.30s`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 kernel:** `lean/Erdos1052OneLeafDiophantine.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, all 10 headline theorems `#print axioms`-audited).
