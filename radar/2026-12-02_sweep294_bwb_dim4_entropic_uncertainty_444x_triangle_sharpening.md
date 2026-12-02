# Sweep #294 — BWB Family Entropic Uncertainty in $\mathbb{C}^4$: Author-Notifiable `4.44x` Sharpening of Theorem 5.4 (`3/20 -> 2/3`) via Green–Jensen + 2-Square SOS (`arXiv:2612.00039`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original author:** Stefano Scacchetti ([arXiv:2612.00039](https://arxiv.org/abs/2612.00039))
- **Contribution:** `contributions/2026-12-02_bwb-dim4-entropic-uncertainty-444x-triangle-sharpening-green-jensen-2square-sos` (#274)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 8bd056768c3382c6`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable `4.44x` sharpening of Theorem 5.4 (`thm:tri`) & elimination of Lemma A.2's Sturm sequence:** 1-line Green's-function + Jensen inequality $\epsilon(p,\mu)\ge \frac{54}{25}\frac{(\mu-p)(1-\mu)}{p+\mu+1}$ plus a 2-square integer Positivstellensatz SOS certificate with $M=(8u-5p)^2(4p+8u)$ proves $\Sigma(\psi)-5 \ge \frac{2}{3}|\langle v_\nu|\psi\rangle|^2$ universally in Lean 4 (vs Scacchetti's `3/20`); 2-subinterval Jensen lifts further past `3/4` (`5.0x`).
  - Universally proves Lemma A.1 (`lem:FJK4`) affine bound in Lean 4, and certifies BWB matrices $V, F_4, H_4, J_4, K_4$, Table 2 overlaps, Lemma 2.5, and all 64 Table 3 skeleton configurations over exact $\mathbb{Q}(i)$.
