# Cycle #520 — Stability in Abstract Classes via Set-Theoretic Techniques (`arXiv:2611.33530`)

- **Paper:** *Stability in abstract classes via set theoretic techniques* (`arXiv:2611.33530`)
- **Authors:** Jeremy Beard (Carnegie Mellon University), Marcos Mazari-Armida (Baylor University)
- **Target Theorems, Independence Framework & Module Applications Audited:**
  1. **$\chi$-Minimal Local Character & Main Stability Theorem (`Sec. 3`, `Theorem 3.4`):**
     - Proved that any abstract class $\K = (K, \lek)$ with Löwenheim–Skolem at $\lambda$, regular uncountable $\chi > |L(\K)|$, $\lambda^{<\chi} = \lambda$, $\mu^{<\arity(L)} < \chi$ ($\mu < \chi$), and independence relation $\dnf$ satisfying **$\chi$-minimal local character** (`Def. 3.1`) admits $|\gS^{<\chi}(A)| \le \lambda$ for all $A \in \K_{\le \lambda}$, hence stability in $\lambda$.
     - Verified the set-theoretic reflection architecture (`Lemmas 2.5–3.3`): taking $(M,\in) \preccurlyeq (H_\theta,\in) \preccurlyeq_n (V,\in)$ with $[M]^{<\chi} \subseteq M$ makes $M$ **CI-closed** and places a Galois-type representative $B'$ inside $M$ via diamond factoring $(\bb, A, B) \sim_{\mathrm{at}} (\bb, A, Q) \sim_{\mathrm{at}} (\bb, A, B')$.
  2. **Applications to Abstract Classes of Modules (`Sec. 4`, `Theorem 4.6`, `Cor. 4.8–4.9`, `Lemma 4.11`):**
     - Specialized to pushout independence $\nfp$ in $R$-Mod under Hypothesis `4.2` (submodules, $RD$-submodules, pure submodules, and $\theta$-pure submodules), establishing stability in $\lambda$ whenever $\lambda^{\operatorname{card}(R) + \aleph_0} = \lambda$ for any AC closed under $*$-submodules — capturing Mittag-Leffler, flat Mittag-Leffler, $\Sigma$-pure injective, and $\kappa^+$-deconstructible classes (`Fact 4.13`).
  3. **Two-Category Generalization (`Appendix A`, `Theorem A.10`, `Fact A.12`):**
     - Audited the generalized $(\calc, \calk)$-homomorphism formulation recovery of Cox's uniform stationarity stability result `[Cox 5.2]`.

## Source Inspection (`main.tex`, `1,361` lines)
- **Lines 718, 730 (`Lemma 4.5 / inter-result` proof):** Wrong span target `"pushout of $A_0 \leq_* B_0, B$"` (`B` is the ambient module, whereas the span being pushed out is **`A_0 \leq_* B_0, A`** per `Def. 3.1` lines 490–494 and line 717 `$B_0 \nfp^B_{A_0} A$`).
- **Line 1307 (`Fact A.12 / cox-result` proof):** Strict inequality `"since $|X| < \chi < \lambda$"` excludes the allowed boundary case $\chi = \lambda$ (condition `(i)` $\lambda^{<\chi} = \lambda$ only forces $\chi \le \lambda$; $|X| < \chi \le \lambda$ suffices).
- **Minor typos:** Line 207 `"such that and"`; line 443 mixed notation `${}^{<\chi}[N]$`; line 750 stray `.`; line 784 `"$\theta$-submodules"` for `"$\theta$-pure submodules"`.

## Verification Artifacts
- Pure-stdlib finite $R$-module ($R \in \{\mathbb{Z}/4\mathbb{Z}, \mathbb{Z}/6\mathbb{Z}\}$) pushout, $RD$/pure hierarchy, Hypothesis `4.2`, Galois orbit counting & two-category diamond verifier: [verify_abstract_class_stability.py](verify_abstract_class_stability.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [AbstractClassStability.lean](AbstractClassStability.lean)
