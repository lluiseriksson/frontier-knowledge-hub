# arXiv:2612.05309 — On the Generalized Franchetta Conjecture for Double EPW Sextics (Cycle #358)

- **Paper:** *On the generalized Franchetta conjecture for double EPW sextics* (`arXiv:2612.05309`, `math.AG`, Robert Laterveer, IRMA CNRS–Université de Strasbourg)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #358 (`6,120 / 6,120` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float exact rational Schubert/Chern/projectors verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Grassmannian $\operatorname{Gr}(2,5)$ & Gushel--Mukai Intersection Theory (`Lemma \ref{FrY}`, `Remark \ref{Psi}`, `Lemma \ref{1st}`, `Remark \ref{diff}`):**
   - Built an exact Pieri + Giambelli Schubert ring solver on $\operatorname{Gr}(2,5)$ ($\dim A^\ast = \binom{5}{2} = 10$, Betti $[1,1,2,2,2,1,1]$, Plücker degree $\sigma_1^6 = 5$) and Gushel--Mukai fourfolds/sixfolds ($\deg_Y(h^4) = 10$).
   - Verified linear independence of $h^2$ and $c_2$ on $H^{2,2}_{alg}(Y)$ via exact Gram determinants $\det G_T = \det\begin{pmatrix}10 & 4\\4 & 2\end{pmatrix} = 4$ and $\det G_Q = \det\begin{pmatrix}10 & 6\\6 & 4\end{pmatrix} = 4$, and confirmed exact homological vanishing slopes $\alpha_T = \frac{2}{5}$ (`c_2(T)`) vs $\alpha_Q = \frac{3}{5}$ (`c_2(Q)`), establishing $\Psi_Y^Q = -\Psi_Y^T$ (reconciling `Lemma \ref{FrY}` using $c_2(T)$ vs `Lemma \ref{ck}` using $c_2(Q)$).
   - Verified parameter-space dominance $\dim \bar{B}_{n=4} = 2\cdot 11 + (\binom{12}{2}-5) - 1 = 82 > 13 = \dim F(\Gr)$ (`Lemma \ref{1st}`) and period-partner fiber dimension $\dim \MM_{GM4} - \dim \MM_{EPW} = 24 - 20 = 4$ (`Remark \ref{diff}`).

2. **Schubert Ring $A^\ast(\operatorname{Gr}(3,6))$, Quotient Ideal $I = (q_4, q_5, q_6)$, and `Claim \ref{d3}` (`Proposition \ref{2nd}`, `eq:c3`, `eq:R`):**
   - Verified exact Pieri multiplication on $\operatorname{Gr}(3,6)$ ($\dim = 20$, Betti $[1,1,2,3,3,3,3,2,1,1]$, degree $\sigma_1^9 = 42$), exact vanishing $q_4 = q_5 = q_6 = 0$ from $c(T)c(Q) = 1$, and exhaustive elimination of all `34` weighted degree $4 \le i \le 8$ monomials in $\QQ[d_1, d_2, d_3]$ into $\QQ[d_1, d_2]$ (`lines 889–900`).
   - Verified the Leray Poincaré polynomial of $S(\Gr) \to \PP^4$ (`[1, 2, 4, 7, 10, 12, 14, 14, 12, 10, 7, 4, 2, 1]`, symmetric, $\dim = 5 \cdot 20 = 100$).
   - Proved symbolically over 6 Chern roots that $c_3(A \otimes B) = 3 c_3(A) + 3 c_3(B) + e_1^3 + 6 e_1 e_2 + 7(e_1^2 f_1 + e_1 f_1^2 + e_2 f_1 + e_1 f_2) + f_1^3 + 6 f_1 f_2$, confirming the exact leading coefficient **`6`** on $d_3$ in $c_3(T^\ast \otimes Q) = 6 d_3 + P(d_1, d_2)$ (`eq:c3`).

3. **$\PP^1$-Fibration Pushforwards & Chow--Künneth / `Corollary \ref{cor4}` / `Lemma \ref{h}`:**
   - Verified exact $\PP^1$-bundle reduction $\pi_\ast(\xi^4) = 2ef + f^3$ (`line 959`) and $\pi_\ast(\xi^5) = e^2 + 3ef^2 + f^4$ (`line 1007`) under $\xi^2 = e + f\xi$.
   - Verified pairwise orthogonality, idempotence, and completeness across all `25` pairs of the 5 Gushel--Mukai algebraic Chow--Künneth projectors $(\pi_Y^0, \pi_Y^2, \pi_Y^{4,alg}, \pi_Y^6, \pi_Y^8)$, the `Corollary \ref{cor4}` pushforward factor $(p_1)_\ast(\Sigma_Y \cdot p_2^\ast h) = 10 \Psi_Y$, and the `Lemma \ref{h}` excess factor $\frac{1}{2}$.

## Artifacts
- Zero-float Python verifier: [`verify_franchetta_epw_sextics.py`](verify_franchetta_epw_sextics.py)
- Deterministic JSON certificate: [`cert_franchetta_epw_sextics.json`](cert_franchetta_epw_sextics.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`FranchettaEpwSextics.lean`](FranchettaEpwSextics.lean)
