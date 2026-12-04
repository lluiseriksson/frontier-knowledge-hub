# Audit & Verification Note — arXiv:2602.21895 (`cassaigne-2602.21895-conjC4`)

**Title:** Symbol frequencies in the Thue--Morse word in base 3/2 and related conjectures  
**Authors:** Julien Cassaigne, Bastián Espinoza, Michel Rigo, Manon Stipulanti  
**arXiv ID:** `arXiv:2602.21895` (`math.CO` / `math.NT` / `math.DS` / `math.CA`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #325  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** (with a sharp spectral-bound refinement + minor errata catches at Table 1 lines 314–315 & Lemma 18 line 1413, plus an **unconditional resolution of Conjecture $(C_4)$ for all binary factors of length $\le 2$**).

Key components audited and independently verified (`merge_version.tex`, 2,139 lines):
1. **Table 1 Base-`3/2` Typo Repair & Desubstitution Index Audit (`lines 314–315` & `Lemma 18 line 1413`):**
   - Table 1 prints `2120021` for $n=23$ (`89/4`, non-integer) and `2120020` for $n=24$ (`87/4`, non-integer); the exact base-$3/2$ expansions are **`2120201`** ($=23$, digit sum $8$, $t_{23}=0$) and **`2120220`** ($=24$, digit sum $9$, $t_{24}=1$). All 27 table entries `0..26` and prefix counts match identically after repair.
   - For indices $3m+r \equiv k \pmod{2^n}$ and $3q_n \equiv 1 \pmod{2^{n+1}}$: cases $r=0,1$ query $t_{2m}$ at $2m \equiv 2q_n k, 2q_n k - 2q_n \pmod{2^{n+1}}$; case $r=2$ queries $t_{3m+2} = \overline{t_{2m+1}}$ at **`2m+1`** (line 1413 prints `2m` where `2q_n k - 4q_n + 1 = 2m+1 ≡ 2q_n k - q_n`). Equation `(eq:des_rec)` / line 1416 is completely exact and verified exhaustively across $n \in \{1..5\}, N \le 1200$.
2. **Sharp $2$-Adic Spectral Contraction (`Section 3.3`, `pro:recrel`):**
   - Exact Laurent polynomial expansion $\widetilde{M}^{(2)}(z) = \frac{1}{9}(1-z^3+z^6)(1-z^2+z^4)$ has integer numerator vector `(1,0,-1,-1,1,1,1,-1,-1,0,1)`.
   - Summing over the four $4$-th roots of unity yields exact Fourier symbol $\frac{4}{81}(9 + 2\cos(2\pi s) - 4\cos(4\pi s))$.
   - Writing $u = \cos(2\pi s) \in [-1,1]$, $9 + 2u - 4(2u^2 - 1) = \frac{105}{8} - 8\left(u - \frac{1}{8}\right)^2 \le \frac{105}{8}$, tightening the paper's triangle-inequality estimate $\|\zeta_2\|_\infty \le \frac{20}{27}$ to the exact global supremum **`35/54 < 20/27 < 1`**!
3. **Regular `(9,4)`-Toeplitz First Differences & Unconditional $|w|\le 2$ Cases of Conjecture $(C_4)$:**
   - Verified $\Delta(\mathbf{t}_{3/2}) = \mathcal{T}({\tt 01?0?10??})$ (`Prop 9`) with stationary matrix eigenvector $(3/5, 2/5, 0)$ ($\freq_{\Delta}({\tt 0})=3/5$, $\freq_{\Delta}({\tt 1})=2/5$).
   - **New Unconditional Corollary for `(C_4)` (`Section 4`, Dekking's $\mathbf{t}' = \varphi(\mathbf{t}_{3/2})$):** On EVERY finite binary prefix $w$, $|w|_{01} - |w|_{10} \in \{-1,0,1\}$ while $|w|_{01} + |w|_{10} = |\Delta(w)|_1$. Combining `Theorem 1` ($\freq_{\mathbf{t}_{3/2}}({\tt 0})=1/2$) with `Prop 9` + Jacobs–Keane unique ergodicity ($\freq_{\Delta}({\tt 1})=2/5$) unconditionally proves that **all length-$2$ factors of $\mathbf{t}_{3/2}$ have exact existing rational frequencies** (`(00,01,10,11) -> (3/10, 1/5, 1/5, 3/10)`), and hence under Dekking's morphism $\varphi(0)={\tt 010}, \varphi(1)={\tt 101}$, **all length-$2$ factors of $\mathbf{t}'$ unconditionally satisfy $(C_4)$** (`(00,01,10,11) -> (1/10, 2/5, 2/5, 1/10)`, closing Dekking's conditional calculation at line 2120).

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_base32_thue_morse_freq.py`):**
   - Pure stdlib integer & `Fraction` verification of base-$3/2$ expansions (`0..26`), $\mathbf{t}_{3/2}$ / $\Delta(\mathbf{t}_{3/2})$ / $\mathbf{t}'$ / $2$-block code trajectories (`N = 10,000`), finite-$N$ `(eq 1416)` filtered desubstitution recurrences (`n=1..5`), Toeplitz matrix eigenvalues, exact polynomial autocorrelation `(9, 1, -2)`, and Chebyshev `35/54` spectral bound, emitting SHA-256 JSON certificate.
2. **Lean 4.36.0 Formalization (`lean/Base32ThueMorseFreq.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) formalizing Toeplitz rational recursion invariants, exact polynomial multiplier autocorrelation `(9, 1, -2)`, sharp Chebyshev contraction `35/54 < 20/27 < 1`, binary transition balance `|cnt01 w - cnt10 w| <= 1` by structural list induction, `C_4` length-2 Dekking rational laws, and the corrected `2m+1 ≡ 2q_n k - q_n (mod 2^{n+1})` congruence, compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
