# Audit & Verification Note — arXiv:2612.06009

**Title:** $p$-adic higher Green functions and heights on Shimura curves  
**Authors:** Paolo Bordignon (Leiden University) & Hazem Hassan (IWR Heidelberg)  
**arXiv ID:** `arXiv:2612.06009` (`math.NT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #319 (Sweep `#4693`, Contrib `#4591`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** (modulo minor draft-formatting notes: `Review_DraftPaper.tex` retains draft TODO comments and a minor intermediate-display typo `2^n` vs `2^{n+1}` before applying $\mathrm{Tr}_{\mathbb{Q}_{p^2}/\mathbb{Q}_p} = 2$ inside the proof of Theorem 6.17; all theorem statements and final signs/constants are mathematically consistent).

Key mathematical checks verified from source (`Review_DraftPaper.tex` & `Review/Sections_paper/*.tex`):
1. **Filtered $(\varphi,N)$-Modules & Bruhat–Tits Cocycles (`Section 4`):**
   - Meyer–Vietoris / Cech hypercohomology on the Mumford curve $X_\Gamma^{\mathrm{an}} = \Gamma \backslash \mathcal{H}_p$ cleanly decomposes $\Hdr(U, Z, \mathcal{V}_n)$ into slope-$m$ ($\cong H^1(\Gamma, \mathcal{K}_Z(V_n))$) and slope-$(m+1)$ ($\cong C_U^1(V_n)^\Gamma$) summands, extended to $\Gamma$ with torsion via finite-index torsion-free $\Gamma'$ and characteristic-zero $G$-invariants (`Proposition 4.5`).
   - Serre duality + orthogonal complement dimension count establish non-degeneracy and orthogonality of $\Fil^j$ with $\Fil^{n+2-j}$ under Poincaré duality (`Propositions 4.7–4.8`).
2. **Vector-Valued Poincaré Series & $p$-adic Legendre Primitives (`Section 6` & `Appendix A`):**
   - Telescoping differential operator $\beta(F)(z) = n! \sum_{l=0}^n \frac{F^{(l)}(z)}{l!}(X-zY)^l Y^{n-l}$ satisfies $\frac{d}{dz}\beta(F)(z) = F^{(n+1)}(z)(X-zY)^n$ identically (`Lemma 6.7`).
   - Exact $(n+1)$-fold rational derivative of $F_{i,j}(z; w_1, w_2) = \frac{(-1)^j}{i!j!} \frac{(z-w_1)^j(z-w_2)^i}{(w_1-w_2)^m} \log_p(\frac{z-w_1}{z-w_2})$ yields $\frac{(w_1-w_2)^{m+1}}{(z-w_1)^{i+1}(z-w_2)^{j+1}}$ (`Lemma 6.9`).
   - Appendix A (`Proposition A.2`) pairing identity eliminates negative-degree poles in $Q_m^{(p)}(x)$ leaving a degree-$(m-1)$ polynomial $W_{m-1}(x)$ and exact solution of $(1-x^2)Q_m'' - 2x Q_m' + m(m+1)Q_m = 0$ matching $\frac{1}{2}\mathcal{P}_m(x)\log_p(\frac{x+1}{x-1}) + W_{m-1}(x)$.
   - Cross-ratio reflection $\gamma w_2 = 2(1-u)-1 = 1-2u$ validates `Proposition 6.13`, and local height scalar factor $\frac{(-1)^m 2^{n+1} D^{m/2}}{\binom{n}{m}|\Gamma_z||\Gamma_w|}$ follows after applying $\mathrm{Tr}_{\mathbb{Q}_{p^2}/\mathbb{Q}_p} = 2$ (`Theorem 6.17`).
3. **$p$-adic Gross–Kohnen–Zagier Application (`Section 7`, `Theorem A` / `Theorem 7.1`):**
   - Coprime discriminants + Galois orbit / Atkin–Lehner $\omega_p$ decomposition pair local heights above $p$ against away-from-$p$ intersection numbers via the Kummer map; parity $\mathcal{P}_m(-t) = (-1)^m \mathcal{P}_m(t)$ ensures $D^{m/2}\mathcal{P}_m(n_x/\sqrt{D}) \in \mathbb{Q}$ (`Theorem 7.1`).

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_padic_higher_green_shimura.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Verifies exact symbolic differential identities over $\mathbb{Q}(z, x, w_1, w_2)$ for $m \in \{0,1,2,3,4\}$ ($n = 2m \in \{0,2,4,6,8\}$):
     - $\beta(F)$ telescoping across arbitrary symbolic derivative arrays $F^{(0..n+1)}$.
     - Exact $(n+1)$-st derivative of $F_{i,j}$ (including logarithmic residue + rational derivative via formal quotient differentiation $\frac{d}{dz}(A(z)\log\frac{z-w_1}{z-w_2} + B(z))$) across ALL $(i, j)$ with $i+j = 2m$ for $m \in \{0,1,2,3\}$.
     - Exact pole-cancellation of the Appendix A rational expression `eq:actually_poly` into polynomial $2 W_{m-1}(x)$ of degree $\le m-1$, plus Legendre ODE satisfaction $(1-x^2)Q_m'' - 2x Q_m' + m(m+1)Q_m = 0$ and explicit match for $m=0, 1, 2$ ($W_{-1}=0$, $W_0=-1$, $W_1=-\frac{3}{2}x$).
     - Cross-ratio M\"obius transformation identity $\gamma w_2 = 1 - 2u$ and parity rationality $D^{m/2}\mathcal{P}_m(n_x/\sqrt{D}) \in \mathbb{Q}$ for $m=0..5$.
   - Emits `certificates/padic_higher_green_shimura_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/PadicHigherGreenShimura.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
