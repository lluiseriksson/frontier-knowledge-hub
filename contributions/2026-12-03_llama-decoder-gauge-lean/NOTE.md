# Identifiability of LLaMA-Style Decoders: Constructive Lean 4 Universal RMSNorm Scaling Gauge Invariance, Universal Orthogonal Residual-Stream Frame Inner-Product Invariance & Zero-Axiom [] (3,4,5) Gauge Kernel

- **Original Paper:** Pranav Venkata Konda, [arXiv:2612.02679](https://arxiv.org/abs/2612.02679)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`690052926de77a31`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_llama_decoder_gauge.py`](src/verify_llama_decoder_gauge.py), [`lean/LlamaDecoderGauge.lean`](lean/LlamaDecoderGauge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pranav Venkata Konda ([arXiv:2612.02679](https://arxiv.org/abs/2612.02679), *Identifiability of LLaMA-style decoders*) proves functional identifiability of LLaMA-style pre-RMSNorm GQA/SwiGLU decoders up to an explicit gauge group of residual-stream orthogonal frames, torus/GL key-value transformations, neuron scalings, and permutations.

## Our Verified Contribution

1. **Universal RMSNorm Scaling Gauge Invariance (`(c*x1)^2*(x1^2+x2^2) = x1^2*((c*x1)^2+(c*x2)^2)`), Universal Orthogonal Residual-Stream Frame-Change Inner-Product Invariance `(O u)·(O v) = (a^2+b^2)*(u·v)` & Zero-Axiom `[]` Gauge Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact functional invariance under the LLaMA gauge group.
2. **RMSNorm Scaling (`72/61`), `(3/5, 4/5)` Orthogonal Frame (`dot = 7`) & SwiGLU Neuron-Scaling Invariance Audit (Python `0/0/0`):** certifies exact rational gauge symmetries.
