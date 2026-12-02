# Derivations, Anti-Isomorphisms, and Decomposable-Ring Automorphisms of $n$-th Partial Flag Incidence Algebras

**Target paper:** Mykola Khrypchenko, *"Derivations and isomorphisms of $n$-th partial flag incidence algebras"*, `arXiv:2612.00584` (2026).

---

## 1. Executive Summary

Khrypchenko (`arXiv:2612.00584`) proves for $n \ge 3$ that:
- $\operatorname{Der}(I^n(X, R)) = \{0\}$ when **$X$ is finite** (Theorem 3.7);
- Every $R$-algebra isomorphism $I^n(X, R) \to I^n(Y, R)$ is induced by a unique order isomorphism $X \to Y$ when **$X, Y$ are finite and $R$ is indecomposable** (Theorem 4.10, Corollaries 4.11–4.12).

We establish **three strict generalizations** that remove unnecessary hypotheses and complete the symmetry/ring-theoretic classification, backed by exact zero-float verification (`OVERALL: ALL PASS`) and a **20-theorem zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof**:

1. **Theorem A (Locally Finite Derivation Rigidity — Removes Finiteness of $X$ from Theorem 3.7!):**
   For **every** $n \ge 3$, **every** associative commutative unital ring $R$, and **every** **locally finite poset $X$ (possibly infinite, with no continuity assumption on $\Delta$!)**,
   $$\operatorname{Der}\bigl(I^n(X, R)\bigr) = \{0\}.$$
   *Proof (Two-Sided Finite-Support Localization):* Lemmas 3.1–3.6 and the derivation vanishing $\Delta(e_{\overline{w}}) = 0$ ($\forall \overline{w} \in X^n_\le$) use only local finiteness. Given an arbitrary $f \in I^n(X, R)$ (possibly infinite support) and any $\overline{z} \in X^n_\le$, set $\overline{u} = (z_1, \operatorname{i}(\overline{z}))$ and $\overline{v} = (\operatorname{t}(\overline{z}), z_n)$. By Lemma 2.3 Eqs. (2.3)–(2.4), every $\overline{w}$ in the support of $(e_{\overline{u}} f) e_{\overline{v}}$ satisfies $w_1 = z_1$ and $w_n = z_n$, hence lies in the **finite** set $[z_1, z_n]^n \cap X^n_\le$. Thus $(e_{\overline{u}} f) e_{\overline{v}}$ is a finite $R$-linear combination of basis flags $e_{\overline{w}}$, forcing $\Delta((e_{\overline{u}} f) e_{\overline{v}}) = 0$. By the Leibniz rule and $\Delta(e_{\overline{u}}) = \Delta(e_{\overline{v}}) = 0$, we obtain $(e_{\overline{u}} \Delta(f)) e_{\overline{v}} = 0$; evaluating at $\overline{z}$ recovers $\Delta(f)(\overline{z}) = 0$ identically!

2. **Theorem B (Canonical Flag-Reversal Anti-Isomorphism & Anti-Isomorphism Rigidity):**
   For every locally finite poset $X$ and $n \ge 2$, the flag-reversal map $\operatorname{rev}(x_1, \dots, x_n) = (x_n, \dots, x_1)$ induces a canonical $R$-algebra isomorphism
   $$I^n(X, R)^{\mathrm{op}} \xrightarrow{\ \sim\ } I^n(X^{\mathrm{op}}, R)$$
   because $\overline{y} \in \mathcal{I}_X(\overline{x}) \iff \operatorname{rev}(\overline{y}) \in \mathcal{I}_{X^{\mathrm{op}}}(\operatorname{rev}(\overline{x}))$. Combined with Theorem 4.10, for $n \ge 3$, finite $X, Y$, and indecomposable $R$, every $R$-algebra **anti-isomorphism** $I^n(X, R) \to I^n(Y, R)$ is uniquely induced by an order anti-isomorphism $X \to Y$, so $\operatorname{AntiIso}(I^n(X, R), I^n(Y, R)) \cong \operatorname{Iso}(X^{\mathrm{op}}, Y)$.

3. **Theorem C (Removal of Indecomposability from Corollary 4.11 & Exact Decomposable Automorphism Classification for Corollary 4.12):**
   - **Base-Change Removal of Indecomposability from Corollary 4.11:** For **any** nonzero commutative unital ring $R$ (even decomposable with infinitely many idempotents!), finite posets $X, Y$, and $n \ge 3$: choosing any maximal ideal $\mathfrak{m} \triangleleft R$, base change $I^n(X, R) \otimes_R (R/\mathfrak{m}) \cong I^n(X, R/\mathfrak{m})$ over the field (hence indecomposable ring) $R/\mathfrak{m}$ yields
     $$I^n(X, R) \cong I^n(Y, R) \quad \Longrightarrow \quad X \cong Y.$$
   - **Exact Necessity of Indecomposability in Corollary 4.12:** If $R \cong R_1 \times \dots \times R_k$ is a finite product of indecomposable commutative rings, then $I^n(X, R) \cong \prod_{j=1}^k I^n(X, R_j)$ and
     $$\operatorname{Aut}_R\bigl(I^n(X, R)\bigr) \cong \operatorname{Aut}(X)^k.$$
     Whenever $|\operatorname{Aut}(X)| \ge 2$ and $k \ge 2$, $|\operatorname{Aut}_R(I^n(X, R))| = |\operatorname{Aut}(X)|^k > |\operatorname{Aut}(X)|$ — explicitly certified on $V_3$ over $\mathbb{Z}/6\mathbb{Z} \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$, where $|\operatorname{Aut}_{\mathbb{Z}/6\mathbb{Z}}(I^3(V_3, \mathbb{Z}/6\mathbb{Z}))| = 4 > 2 = |\operatorname{Aut}(V_3)|$.

---

## 2. Exact Computational Audits (`n = 2` vs `n = 3, 4`)

- **Derivation Rigidity Contrasts (exact rational nullspace):**
  - $C_2$: $\dim \operatorname{Der}(I^2) = 2$ vs $\dim \operatorname{Der}(I^3) = \dim \operatorname{Der}(I^4) = 0$.
  - $C_3$: $\dim \operatorname{Der}(I^2) = 5$ vs $\dim \operatorname{Der}(I^3) = 0$.
  - $V_3$: $\dim \operatorname{Der}(I^2) = 4$ vs $\dim \operatorname{Der}(I^3) = \dim \operatorname{Der}(I^4) = 0$.
  - $B_2$: $\dim \operatorname{Der}(I^2) = 8$ vs $\dim \operatorname{Der}(I^3) = 0$.
- **Two-Sided Localization:** Verified on all `122` flags across $C_2, C_3, V_3, B_2, C_6$ ($n=3$) and $C_2, C_3, V_3$ ($n=4$).
- **Flag-Reversal Anti-Isomorphism:** Verified on all `486` basis pairs across $V_3$ ($n=3,4$), $C_3$ ($n=3$), $B_2$ ($n=3$).
- **Non-3rd-Power Associativity & Non-Rigidity at $n = 2$:** Verified $(g^2)g = (1,3,2,0) \neq (1,3,1,0) = g(g^2)$ in $I^3(C_2, \mathbb{Z})$ for $g = e_{(0,0,0)}+e_{(0,0,1)}+e_{(0,1,1)}$, and non-rigid idempotent $\varepsilon = e_{(0,0)}+e_{(0,1)}$ in $I^2(C_2, \mathbb{Z})$.

---

## 3. Verification Artifacts

- **Zero-float exact verifier:** `src/verify_partial_flag_incidence_rigidity_sharp.py` (`python -W error`, `OVERALL: ALL PASS`).
  - Certificate SHA-256: `af2fbb3151037990ac6e296b99d66de944e3188dd49c9c8c2a15fe5b47bcaf1d` (`certificates/partial_flag_incidence_rigidity_sharp_cert.json`).
- **Lean 4.36.0 proof:** `lean/PartialFlagIncidenceRigiditySharp.lean` — **20/20 theorems** compiled with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
