# Cycle #565 — HOD-Supercompactness, Homogeneous Radin-Like Forcing, and Woodin's Dichotomy (`arXiv:2611.37205`)

- **Paper:** *HOD-supercompactness and the optimality of Woodin's HOD dichotomy*
- **Authors:** Hannes Jakob, Eyal Kaplan, Alejandro Poveda
- **arXiv ID:** `2611.37205` (`math.LO`, local source `papers/2611_37205/arxiv.tex`, 2019 lines)
- **Domain:** Set Theory / Large Cardinals / Inner Model Theory ($\HOD$, Prikry–Gitik–Radin Iterations)

## 1. Core Results Audited

1. **Self-Inverse Automorphisms Modulo Equivalence (`Lemmas 2.2–2.6`):**
   - Over a forcing poset $(\mathbb{P}, \leq)$ with equivalence $p \sim q \iff p \leq q \land q \leq p$, an order-preserving map $\Gamma : \mathbb{P} \to \mathbb{P}$ with $\Gamma^2(p) \sim p$ is automatically a dense embedding.
   - For any $\mathbb{P}$-generic filter $G$, $\Gamma^{-1}[G]$ coincides with the upward closure of $\Gamma[G]$ and is itself $\mathbb{P}$-generic, yielding parameter-free sentence transfer ($p \Vdash \varphi(\check{\vec{x}}) \iff \mathbf{1} \Vdash \varphi(\check{\vec{x}})$) and $\HOD^{V[G]} \subseteq \HOD^V$.
2. **Canonical Coherent Sequences and Global $\OD$ Well-Order (`Lemma 2.13`, `Setup 3.1`):**
   - Under $V = \mathrm{gHOD}$ and $\kappa$ supercompact, coherent measure sequences $\mathcal{U} = \langle \mathcal{U}_{\alpha,\beta} : \alpha \leq \kappa, \beta < o^{\mathcal{U}}(\alpha) \rangle$ reach order $o^{\mathcal{U}}(\kappa) = \kappa^+$ while preserving the canonical lexicographic well-order $\prec$ of $\HOD$ on $H_{\alpha^+}$, and canonical functions $\vec{f}$ satisfy $j_{\alpha,\sigma}(\vec{f})^\alpha_\tau = f^\alpha_\tau$.
3. **Extended $\tau$-Coherency, Minimal Stems, and Unique Regularization (`Def. 3.3`, `Lemma 3.8`, `Def. 3.9`):**
   - Extending Gitik's poset to Mitchell orders $o^{\mathcal{U}}(\alpha) \leq \alpha^+$, a $\tau$-coherent sequence $t = \langle \delta_0, \dots, \delta_{n-1} \rangle$ has a unique minimal equivalent representative $\reg(t)$ satisfying $b_{\reg(t)} = b_t$, computed constructively in $< |t|$ greedy deletion steps whenever $o^{\mathcal{U}}(\delta_{i-1}) < f^{\delta_i}_{o^{\mathcal{U}}(\delta_i)}(\delta_{i-1})$.
4. **Main Theorem — Homogeneous Radin-Like Iteration (`Thm. 4.11`, `Thm. 5.3`, `Thm. 5.4`):**
   - The nonstationary-support Prikry/club-shooting iteration $\mathbb{P}_{\kappa+1}$ is almost homogeneous modulo equivalence via the Case A / Case B / Case C pure-extension partition of $\mathbb{Q}_\beta$ (`Claims 4.11.4` & `Subclaim 4.11.6`) and yields a cardinal-preserving generic extension where the HOD hypothesis holds, $\kappa$ is the first $\HOD$-supercompact cardinal, and $\kappa$ carries a club $C \subseteq \kappa$ of cardinals measurable in $\HOD$.
5. **Counterexample to Woodin's Singular-Successor Cofinality Conjecture (`Thm. 6.1`):**
   - Starting from $\kappa^+$-\!supercompact $\kappa$ with $V = \mathrm{gHOD}$, supercompact Radin forcing $\mathbb{R}_u^{\sup}$ produces a generic extension where $\kappa$ is singular strong limit with $\kappa^{+\HOD} = \kappa^{+V} < \kappa^{++V} = \kappa^{+V[G]}$ and $\cf(\kappa^{+\HOD}) = \cf^{\HOD}(\kappa) = \omega_1$, refuting Woodin's conjecture that $\cf(\gamma^{+\HOD}) = \omega$ must always hold whenever $\gamma^{+\HOD} < \gamma^+$.

## 2. Source Audit Notes (Verified Minor Typos in `arxiv.tex`)

- Line 320 (`Theorem (Woodin)`): writes `\lambda^{+M}=\lambda` instead of `\lambda^{+M}=\lambda^+` (cf. line 212 `\lambda^{+N}=\lambda^+`).
- Line 1461 (`Theorem 4.11` proof): writes `upward closure of \Gamma_{\vec{\pi}}[H_\beta]` for the defining domain filter, which should be `\Gamma_{\vec{\pi}}[G_\beta]`.
- Line 1614 (`Claim 4.11.5` proof): writes `X_t := Y_y \cap Z_t` instead of `Y_t \cap Z_t`.
- Lines 1634–1636 (`Subclaim 4.11.6` proof): writes `\min(r)>\Xi` (for `\min(s)>\Xi`), `\xi \in \Suc_{T^*}(s)` in the definition of `\Suc_{T^*}(s)` (should be `\Suc_T(s)`), and `\reg((s_0^G)^\frown r)^\frown r^\frown \langle\xi\rangle` (should use `s`, not `r`, twice).

## 3. Verification Artifacts

- `verify_hod_supercompact_woodin_dichotomy.py`: Pure-stdlib zero-float verification over finite preordered posets with self-inverse automorphisms mod equivalence, Mitchell-rank $\tau$-coherent algebras, greedy regularization $\reg(t)$ idempotence/uniqueness, Case A/B/C extension invariance, canonical $\OD$ tuple lexicographic well-orders, and finite Factor-Lemma Radin club models.
- `HodSupercompactWoodinDichotomy.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
