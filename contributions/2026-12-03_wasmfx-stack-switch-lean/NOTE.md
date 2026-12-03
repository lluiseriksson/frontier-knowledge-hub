# Evaluating Stack Switching in WebAssembly: Constructive Lean 4 Universal Deep-Stack WasmFX-over-Asyncify Cost Crossover (d > c_fx -> c_fx < a + b*d) & Depth Monotonicity

- **Original Paper:** Ezra Cooper, Amy Yin, Frank Emrich, Daniel Hillerstrom, Andreas Rossberg et al., [arXiv:2612.03634](https://arxiv.org/abs/2612.03634)
- **Date (UTC):** 2026-12-03T17:02:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75bfada94fcbfb6b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_wasmfx_stack_switch.py`](src/verify_wasmfx_stack_switch.py), [`lean/WasmfxStackSwitch.lean`](lean/WasmfxStackSwitch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ezra Cooper, Amy Yin, Frank Emrich, Daniel Hillerstrom, Andreas Rossberg et al. ([arXiv:2612.03634](https://arxiv.org/abs/2612.03634), *Evaluating Stack Switching in WebAssembly*) evaluate WasmFX native effect-handler stack switching across C, Go, Kotlin, and OCaml on V8, Wasmtime, and Wizard, beating Asyncify on deep stacks.

## Our Verified Contribution

1. **Universal Deep-Stack WasmFX-over-Asyncify Cost Crossover (d > c_fx -> c_fx < a + b*d) & Depth Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Shallow-vs-Deep Stack Cost Crossover Audit (Python `0/0/0`, `75bfada94fcbfb6b`):** exact-Q/integer verification.
