# Cycle #1014 - Alexander I. Efimov (arXiv:2510.17010): Rigidity of Localizing Motives and Corepresentability of TR

- **Source:** arXiv:2510.17010 (*Rigidity of the category of localizing motives*, Alexander I. Efimov).
- **Topic:** Proof that the category of localizing motives $\operatorname{Mot}^{\operatorname{loc}}_{\mathcal{E}}$ over a rigid symmetric (or $\mathbb{E}_2$-monoidal) category $\mathcal{E}$ is rigid in the sense of Gaitsgory-Rozenblyum, together with corepresentability of topological restriction $\operatorname{TR}(R)$, topological cyclic homology $\operatorname{TC}(R)$, big Witt vectors $W_{\mathrm{big}}(R)$, and refined negative cyclic homology.
- **Key Verified Facts:**
  - Exact integer power-series verification of big Witt vectors $W_N(\mathbb{Z}) = (1 + t \mathbb{Z}[[t]])/(t^{N+1})$, checking ghost coordinate homomorphism $w_n(f) = -[t^n](t f'/f)$ under both Witt addition (power-series multiplication) and Witt multiplication via Frobenius/Verschiebung identities, plus rational Witt subring $W_{\mathrm{rat}} \subset W_{\mathrm{big}}$.
  - Exact trace-class / dualizability matrix trace identity checks over $\mathbb{Z}$ for finite-dimensional transition morphisms.
  - 20 Lean 4 theorems formally check dualizable Calkin/trace indices, truncation shifts, and big Witt index divisibility bounds in pure constructive `Nat`.
