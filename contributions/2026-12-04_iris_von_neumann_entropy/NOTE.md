# Audit & Constructive Formalization — `arXiv:2612.05431` (IRIS)

- **Target paper:** Markus B. Fröb and Gandalf Lechner, *"IRIS: State distinguishability on von Neumann algebras and axiomatic characterisations of relative entropy"* (`arXiv:2612.05431`, `math-ph`, December 2026)
- **Audit Scope:** Full inspection of source `EntropyCharacterizations-arxiv.tex` (2,385 lines), exact pure-stdlib rational (`Fraction` / `int`) certification, and 20-theorem constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Verified Findings & Errata

### Finding F1 — Sign Contradiction in Corollary 3.4(c) Proof (Line 1383 vs Eq. (3.15) Line 1349)
- **Eq. (3.15) (line 1349, TRUE):** For a normalized convex generator $f$ ($f(1)=0$, $f'_-(1)=1$) and dual $\widehat{f}(t) = t f(1/t) + (2+\nu(\{1\}))(t-1)$,
  $$D_f^{\mathcal{M}}(\varphi_2, \varphi_1) = D_{\widehat{f}}^{\mathcal{M}}(\varphi_1, \varphi_2) + \bigl(2 + \nu(\{1\})\bigr)\bigl(\varphi_2(1) - \varphi_1(1)\bigr).$$
- **Proof defect (line 1383):** The proof states that adding $(2+\nu(\{1\}))(t-1)$ to $f^*(t)=t f(1/t)$ *"changes the generator integral by $(2+\nu(\{1\}))(\varphi_1(1)-\varphi_2(1))$,"* without inverting the sign when solving for $D_f(\varphi_2, \varphi_1) = D_{f^*}(\varphi_1, \varphi_2)$. Explicitly, adding $c(t-1)$ to $f^*$ yields
  $$D_{\widehat{f}}(\varphi_1, \varphi_2) = D_{f^*}(\varphi_1, \varphi_2) + c(\varphi_1(1)-\varphi_2(1)) \implies D_f(\varphi_2, \varphi_1) = D_{\widehat{f}}(\varphi_1, \varphi_2) + c(\varphi_2(1)-\varphi_1(1)).$$
- **Discrepancy:** Using the proof's sign flips the boundary correction by $2(2+\nu(\{1\}))(\varphi_2(1)-\varphi_1(1))$ whenever $\varphi_1(1) \neq \varphi_2(1)$. Verified exactly on self-dual piecewise-linear generators $f(t) = \delta(t-1)_+ + (t-1)$ ($\widehat{f}=f$, $\nu = \delta\,\delta_1$).

### Finding F2 — Dimensional Typo in Lemma 4.6 (Line 1850) & Minor Manuscript Typos
- **Lemma 4.6 (line 1850):** Defines $U_n : \mathbb{C}^2 \to (\mathbb{C}^2)^{\otimes n} \cong \mathbb{C}^{2^n}$ literally as $U_n(x) := (x_1, x_2, \dots, x_2)$ (*$n$-tuple* wording), which is strictly dimensionally mismatched for all $n \ge 3$ ($n < 2^n$; at $n=3$, $3$ vs $8$).
- **Repaired operator:** Setting $U_n(x_1, x_2) = x_1 e_1^{\otimes n} + x_2(\mathbf{1}_{2^n} - e_1^{\otimes n})$ (1 entry $x_1$, $2^n-1$ entries $x_2$) makes $U_n$ a unital positive (UCP on commutative domain/codomain) map satisfying $q_1^{\otimes n} \circ U_n = q_1$ and $q_t^{\otimes n} \circ U_n = q_{t^n}$ for all $n \ge 1$ (certified for $n=1\dots 6$).
- **Minor typos noted:**
  1. Example 3.3 (line 953) refers to $M_n(\mathbb{C})$ instead of $M_2(\mathbb{C})$.
  2. Lemma 4.3 (line 1643) writes $p_n \in [0,1]_{\mathcal{M}^{\otimes n}}$ (effect cone) in place of the projection lattice $\mathcal{P}(\mathcal{M}^{\otimes n})$.

---

## Certified Mathematical Results
1. **Comparison-Region Geometry & Uniqueness Kernel (Section 2 & Appendices A–B):**
   - Exact Minkowski polygon equivalence $\tfrac{1}{2}P_{(1/2,0)} + \tfrac{1}{2}P_{(0,1/2)} = \tfrac{1}{4}P_{(1,0)} + \tfrac{3}{4}P_{(1/3,2/3)}$ (line 344).
   - Extremal parametrization $v_{a,b} = \bigl(\tfrac{b(1-a)}{b-a}, \tfrac{1-a}{b-a}\bigr)$ (line 2068), 3-Dirac measure identity (line 2115), and Radon uniqueness kernel identity $(b-a)(E_{P_{v_{a,b}}}(t) - (1-t)_+)$ (line 2142).
2. **Uhlmann Fidelity Separation (Example 3.3, lines 953–961):** $\varphi_1(a_\epsilon)\varphi_2(a_\epsilon^{-1}) = (s + \epsilon(1-s))^2 < s$ for small $\epsilon > 0$.
3. **Theorem 3.6 Exact Petz vs Integral $\chi^2$ Gap ($M_2(\mathbb{Q}) \oplus \mathbb{Q}$):**
   - Exact algebraic cancellation gives $\delta_\epsilon S_{\chi^2} = \frac{(a^2+b^2)\epsilon^2}{1-\epsilon^2}$ ($10/99$ at $a=1,b=3,\epsilon=1/10$).
   - Certified piecewise quadratic support envelope on $[19/20, 61/20]$ yields $\delta_\epsilon D_{\chi^2} \le 220363/2400000 < 10/99$, proving a strict gap $\ge 728021/7920000 > 1/125$ (`iris_von_neumann_entropy_cert.json`).
4. **Proposition 4.4 Mixed-State Normalization:** Exact convex-combination mass restoration $(1-t)\tilde{\omega} + t\psi_1 = 1$.

---

## Verification Evidence
- **Zero-float Python verifier:** `src/verify_iris_von_neumann_entropy.py` (`python -W error`) -> `OVERALL: ALL PASS`, `ELAPSED_MS: 40`, SHA-256 `792c2463bbef7d762f40c594b97ea2538bf8f545a3893ef9831ad57d2fcb1670`.
- **Lean 4.36.0 proof:** `lean/IrisVonNeumannEntropy.lean` (`lean -DwarningAsError=true`) -> 20/20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
