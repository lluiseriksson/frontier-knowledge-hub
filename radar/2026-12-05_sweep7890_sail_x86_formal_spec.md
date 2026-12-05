# Sweep #7890 — sail-x86: Formalizing x86-64 for Execution & Machine Code (`arXiv:2611.40606`, Cycle #548)

- **Date:** 2026-12-05
- **Paper:** *sail-x86: Formalizing x86-64 for Full-System Execution and Machine-Code Verification*, `arXiv:2611.40606` (`Formal ISA Specification / Sail / Symbolic Equivalence Checking`)
- **Contribution:** [#7622 — `contributions/2026-12-05_sail_x86_formal_spec/NOTE.md`](../contributions/2026-12-05_sail_x86_formal_spec/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7920` | **Lemma ID:** `LEM-2026-12-05-333315908`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=29`, 65,536x4 bitvector exhaustives) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `f41d8466a9649456cf1faa3f272fa694f40b006f154eecebd413b07a84198f30`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems proving universal PAVGB quarter-rounded interpolation, avg-up+avg-dn conservation, branchless PSUBUSB equivalence, FFmpeg div255 x=128 refutation, and 6,192-block corpus totals
Verified exhaustive 65,536-pair zero-float checks for PSUBUSB 9-bit borrow masking, PAVGB byte-wraparound upsampling, and div255 floor vs round-to-nearest separation
Recorded Intel SDM SHL EAX CL=0 bug, BSF/BSR zero-operand Linux dependency, and 20x Linux boot speedup (681s -> 33s) from sail-llvm i128 lowering
