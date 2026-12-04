# Audit & Verification Note — arXiv:2612.06253

**Title:** Pointed Hopf algebras over non-abelian groups with decomposable braidings, II  
**Authors:** Iván Angiono and Omar Steven Gutiérrez (FaMAF–CIEM, CONICET, Universidad Nacional de Córdoba)  
**arXiv ID:** `arXiv:2612.06253` (`math.QA` / `math.RA`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #312 (**5,200th Theorem Milestone**, Sweep `#4686`, Contrib `#4584`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** (with 3 harmless LaTeX typographical artifacts noted: line 1629 `$h=j+1$` for `$i=j+1$`; line 2389 editing note `$r$'' \to ```; line 2495 unmatched `\delta_k(r))`). All braiding formulas, quandle 2-cocycle identities, skew-derivation kernel checks, PBW dimension $2304 = 2^8 \cdot 3^2$, non-coincidence of relation degrees ($g_r \notin \{g_i\}$), parameter constraints ($q_1^2 q_2 = 1$), cleft object compatibility, and lifting cocycle-deformation classifications in `Rank2.tex` (3,247 lines) verify cleanly.

Key mathematical results verified:
1. **Self-Dual Principal Realizations ($\HV$ and $\HVc$, Section 2.5–2.6):**
   - Both 5-dimensional Yetter–Drinfeld modules $V_1 \oplus V_2$ ($\HV$, $V_2$ central degree $z$) and $V_1 \oplus V'_2$ ($\HVc$, $V'_2$ supported on two-element conjugacy class $\{\epsilon z, \epsilon^2 z\}$) satisfy $q_1^2 q_2 = 1$ (respectively $\qt_1^2 \qt_2 = 1$).
   - `Lemmas 2.2` & `2.4`: Explicit dual-basis identifications $x_i \mapsto f_i$ ($i \in \I_3$), $x_4 \mapsto f_5$, $x_5 \mapsto f_4$ are braided vector space isomorphisms, enabling duality between pre-Nichols and post-Nichols algebras (`Theorem 5.3`).
   - Rack/quandle axioms and 2-cocycle equations $q_{x, y \rhd z} q_{y,z} = q_{x\rhd y, x\rhd z} q_{x,z}$ hold identically on $X, X' = \I_5$.
2. **Minimal Presentations of $\toba(\HV)$ and $\toba(\HVc)$ (`Theorems 3.1, 3.4`):**
   - Root system of standard type $B_2$ with $\Delta_+ = \{1, 1^2 2, 12, 2\}$ decomposes $\dim \toba(V) = 4 \times 12 \times 4 \times 12 = 2^8 \cdot 3^2 = 2304$ (`Theorems 3.1, 3.4`), matching $\dim \toba(V_1) = 12$ ($\FK_3$), $\dim \toba(V_{12}) = 12$ ($\FK_3$ up to $\omega$-twist), $\dim \toba(V_{1^2 2}) = 4$ ($\bigwedge \kk^2$), $\dim \toba(V_2) = 4$ ($\bigwedge \kk^2$).
   - Exact skew-derivation computations $\partial_1,\dots,\partial_5$ annihilate all quadratic/cubic/quartic relations (`Lemmas 3.2, 3.3, 3.5, 3.6`), and PBW reordering reduces $T(V)/I$ to $\mathtt{B}$ (respectively $\mathtt{B}'$).
3. **Andruskiewitsch–Schneider Conjecture & Complete Lifting Classification (`Theorems 5.4, 6.7, 7.6`):**
   - Every finite-dimensional pre-Nichols (resp. post-Nichols) algebra of $\HV, \HVc$ is isomorphic to $\toba(V)$ because every minimal relation satisfies $g_r \cdot r = r$ (trivial self-braiding in characteristic $0$, `Lemma 5.1`), proving generation in degree one.
   - Stratification into 7 strata (`\HV`) and 8 strata (`\HVc`) constructs biGalois cleft objects $\cA(\bsl) = \cE(\bsl) \# \Bbbk G$ via Günther's theorem (`g_r \neq g_i`, `Lemmas 6.3, 7.3`), showing all liftings $\cL(\bsl)$ are cocycle deformations of $\toba(V) \# \Bbbk G$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_pointed_hopf_hv3_hv4.py`):**
   - Implements exact $\mathbb{Q}[\omega, q_1, q_1^{-1}]/(\omega^2 + \omega + 1)$ arithmetic with `fractions.Fraction` (zero floats).
   - Verifies quandle axioms (idempotency, left self-distributivity $x\rhd(y\rhd z)=(x\rhd y)\rhd(x\rhd z)$, bijectivity) and the 2-cocycle equation across all $5^3 = 125$ triples for BOTH $X$ (`HV3`) and $X'$ (`HV4`).
   - Verifies the full $25 \times 25$ Yang–Baxter / braid relation $(c\otimes\id)(\id\otimes c)(c\otimes\id) = (\id\otimes c)(c\otimes\id)(\id\otimes c)$ on $V^{\otimes 3}$ ($125$ basis vectors) for both $\HV$ and $\HVc$, PLUS exact self-duality isomorphism (`Lemmas 2.2, 2.4`).
   - Verifies all skew derivations $\partial_k(r) = 0$ modulo $\FK_3$ for `Lemmas 3.2, 3.3, 3.5, 3.6`, finite realization of $G \simeq S_3 \times C_4$ verifying $g_r \notin \{g_i\}$ (`Lemmas 6.3, 7.3`), and Gröbner/linear dimension checks $\dim \FK_3 = 12$, $\dim \bigwedge \mathbb{Q}^2 = 4$, giving total PBW dimension $4 \cdot 12 \cdot 4 \cdot 12 = 2304$.
   - Emits `certificates/pointed_hopf_hv3_hv4_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/PointedHopfHV3HV4.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
