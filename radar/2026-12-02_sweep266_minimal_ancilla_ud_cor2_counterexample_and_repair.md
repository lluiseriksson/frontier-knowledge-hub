# Sweep #266 — Minimal Ancilla Dimensions for Unambiguous Discrimination: Corollary 2 Counterexample & Repair (`arXiv:2612.02410`)

- **Date (UTC):** 2026-12-02T07:43:22Z
- **Original authors:** Anna Honeycutt & Eric Chitambar ([arXiv:2612.02410](https://arxiv.org/abs/2612.02410))
- **Contribution:** `contributions/2026-12-02_minimal-ancilla-ud-corollary2-counterexample-repaired-iff-and-sylvester-rank` (#245)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 905880a3febab655`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Author-notifiable counterexample to Corollary 2 as stated: on the paper's own 4-state tilted Bell Gram matrix ($\lambda=1/4$), $q=(0,0,0,0)$ satisfies `24/24` eq. (4) triples yet $q_1 q_2 = 0 \ne 1/4 = |G_{12}|^2$ and $d_A=2 \ne 1$; plus strict $q_i < 1$ necessity.
  - Complete repaired IFF theorem: principal ($q_j q_k = |G_{jk}|^2$) + off-diagonal ($q_i G_{kj} = G_{ki} G_{ij}$) minors with $0 \le q_i < 1$ jointly force rank-1 PSD $q_a \tilde{G} = v v^\dagger$.
  - Exact Sylvester determinant for Section IV.C rank-$(N-1)$ family + Section IV.D audit (line 431 unnormalized $|\psi_2\rangle$ norm$^2=3/2$, repaired PD $q_2=9/8>1$).
