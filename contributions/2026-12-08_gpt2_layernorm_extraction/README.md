# Full-parameter Extraction of GPT-2

- **arXiv ID:** `2612.10948` (`cs.CR`)
- **Authors:** Shi Tang, Sunan Wang
- **Paper:** *Full-parameter Extraction of GPT-2*
- **Corpus Coordinates:** Batch 250 (`#1958`), `SW=19965`, `CN=18469`

## Summary of Verified Results

1. **Exact LayerNorm Centering & Rank-$(d-2)$ Tangent Projector (`lem:ln-large`, `eq:can-score`):**
   Pure-`Fraction` linear algebra on rational centered spheres ($\mathbf{1}^\top \mathbf{u} = 0$, $\|\mathbf{u}\|^2 = d$) proves exact idempotence $\Pi^2 = \Pi$ of $\Pi = I - \frac{1}{d}\mathbf{1}\mathbf{1}^\top$, $\mathrm{Tr}(D_{\mathbf{u}}) = d - 2$ for $D_{\mathbf{u}} = \Pi - \frac{1}{d}\mathbf{u}\mathbf{u}^\top$, nullity $D_{\mathbf{u}}\mathbf{1} = D_{\mathbf{u}}\mathbf{u} = \mathbf{0}$, and $D_{\mathbf{u}}^2 = D_{\mathbf{u}}$.
2. **Canonical Gauge Reduction & Large-Scale Flattening (`eq:reader`, `prop:flat`):**
   Exact matrix checks verify invariance of normalized attention scores under constant-vector residual gauge shifts and exact scaling $\mathrm{LN}_0(\lambda \mathbf{u} + \mathbf{r})$ leading order $\lambda^{-1}$ remainder matching $D_{\mathbf{u}}\mathbf{r}$.
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/Gpt2LayerNormExtraction.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for scaled centering sums, zero-mean shift invariance, orthogonal projector traces, canonical weight factorizations, and residual norm bounds.

## Verification

- Python (`python -W error verify_gpt2_layernorm_extraction.py`): zero-float exact rational matrix verification.
- Lean 4.36.0 (`lean/Gpt2LayerNormExtraction.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
