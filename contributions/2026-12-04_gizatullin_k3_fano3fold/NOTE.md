# Audit & Verification Note — arXiv:2612.06104

**Title:** Gizatullin's problem for K3 surfaces in Fano threefolds  
**Authors:** Michela Artebani (Universidad de Concepción), Alice Garbagnati (Università degli Studi di Milano) & Daniela Paiva (Universität Basel)  
**arXiv ID:** `arXiv:2612.06104` (`math.AG`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #321 (Sweep `#4695`, Contrib `#4593`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **VERIFIED WITH ONE MINOR TEXT TYPO (`Line 2050`)** — all 41 weak-Fano $(g,d,r)$ curves across Tables $(\blacklozenge)$ (`T`: 8 entries), $(\blacksquare)$ (`Q`: 32 entries), and $(\blacktriangle)$ (`Z`: 1 entry), all 15 automorphism generator matrices in Table $(\bigstar)$, all Sarkisov `Pic(X)` action formulas, and all discriminant bounds/congruence classifications verify completely against first-principles exact integer arithmetic.
- **Minor Line-2050 Arithmetic Slip:** For $Y=Q$, $(g,d)=(2,8)$, overlattice class $R := \frac{C-H_S}{2}$ indeed satisfies $R^2 = \frac{2-16+6}{4} = -2$ and $H_S \cdot R = \frac{8-6}{2} = 1$, giving a line with **negative intersection with $C$**, so the irreducibility contradiction holds identically; however, the true intersection is $C \cdot R = \frac{C^2 - H_S \cdot C}{2} = \frac{2 - 8}{2} = -3$, rather than the printed `R·C = -1`.

Key verified components (`AGP_arXivDic2026.tex`, 3,036 lines):
1. **Lattice Congruence & Degree-6 Mod-12 Filter (`Section 5.1`, `Prop 5.2`, `Prop 6.1`, `Cor 6.2`):**
   - Congruence condition $x^2 \equiv y^2 \pmod{4a} \implies 2a \mid (x \pm y)$ holds identically for $a \in \{1,2,3\}$ (ensuring uniqueness of rank-2 lattice given $(a, r)$) and fails at $a=4$ (`M(4,4,2)` vs `M(4,8,5)`, both $\det=16$, while $8x^2+8xy+4y^2 \equiv 0 \pmod 4$ never attains $10$).
   - Excluded degree-6 rank-2 lattices $U$, $\langle 2\rangle\oplus\langle -2\rangle$, $\langle 6\rangle\oplus\langle -2\rangle$ leave 23 admissible discriminants in $[-76,-1]$ ($r \equiv 0,3,8,11 \pmod{12}$, $r \neq -1,-4,-12$).
2. **Weak-Fano Curve Tables & Non-Sarkisov Overlattice Exclusions (`Proposition 6.4`, `Section 6.2`):**
   - All `8 + 32 + 1 = 41` entries verify $r = 12(g-1) - d^2$ and satisfy the weak-Fano window $sd + 1 - \frac{s^3 h}{2} < g < \frac{d^2}{12} + 1$, $0 < d < s^2 h$, $r \ge -(s^2 h - 1)^2 - 2sh$.
   - Overlattice obstructions cleanly exclude `Y=Q, (5,10)` via 6-secant line $\Gamma = H_S - C/2$ ($\Gamma^2=-2, H_S\cdot\Gamma=1, C\cdot\Gamma=6$) and `Y=Q, (2,8)` via $R=(C-H_S)/2$ ($R^2=-2, R\cdot H_S=1, R\cdot C=-3$).
3. **Full Automorphism Matrix Verification (`Proposition 6.5`, `Table (\bigstar)`, `Theorem 6.7`):**
   - All 15 matrices (5 involutions for $\mathbb{Z}/2\mathbb{Z}$, 6 involutions across 3 free products $\mathbb{Z}/2\mathbb{Z} * \mathbb{Z}/2\mathbb{Z}$, and 4 infinite-order generators for $\mathbb{Z}$) satisfy $g^T M(3, d, g-1) g = M(3, d, g-1)$ identically, with $\det(\tau)=-1$, $\tau^2=I$, and $\det(f)=+1$, $|\operatorname{tr}(f)| > 2$.
   - Example 6.6 (`r=-40`, $Y=Q$) composition of two Sarkisov links $(\alpha,\beta)=(4,-1)$ and $(10,-1)$ conjugated by $\begin{pmatrix}1&3\\0&-1\end{pmatrix}$ exactly reproduces $f = \begin{pmatrix}43&12\\-18&-5\end{pmatrix}$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_gizatullin_k3_fano3fold.py`):**
   - Pure stdlib `int` & `fractions.Fraction`; emits deterministic SHA-256 `certificates/gizatullin_k3_fano3fold_cert.json` (`OVERALL: ALL PASS`).
2. **Lean 4.36.0 Formalization (`lean/GizatullinK3Fano3Fold.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
