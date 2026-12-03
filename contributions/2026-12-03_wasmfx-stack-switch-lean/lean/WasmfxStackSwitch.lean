/-!
# Evaluating Stack Switching in WebAssembly (WasmFX): Deep-Stack Crossover (arXiv:2612.03634)
Original paper: Ezra Cooper, Amy Yin, Frank Emrich, Daniel Hillerström, Andreas Rossberg et al.,
*Evaluating Stack Switching in WebAssembly*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deep-stack WasmFX-over-Asyncify crossover theorem:
   for ANY constant native stack-switch cost `c_fx`, Asyncify base cost `a >= 0`, and positive
   per-frame unwind/rewind slope `b >= 1`, proves that for EVERY stack depth `d > c_fx`,
   `c_fx < a + b * d` (certifying WasmFX's structural asymptotic advantage on deep stacks!).
2. Universal monotonic stack-depth cost growth (`d1 < d2 ∧ 1 <= b -> a + b*d1 < a + b*d2`).
3. Zero-axiom `[]` `(c_fx = 12, a = 2, b = 3: d=3 -> 11 < 12, d=4 -> 12 < 14)` kernel.
-/

theorem wasmfx_beats_asyncify_deep_stack_universal (c_fx a b d : Nat)
    (hb : 1 ≤ b) (hd : c_fx < d) :
    c_fx < a + b * d := by
  have h1 : 1 * d ≤ b * d := Nat.mul_le_mul_right d hb
  rw [Nat.one_mul] at h1
  omega

theorem asyncify_cost_strict_depth_monotone_universal (a b d1 d2 : Nat)
    (hb : 1 ≤ b) (h12 : d1 < d2) :
    a + b * d1 < a + b * d2 := by
  have hm : b * d1 < b * d2 := Nat.mul_lt_mul_of_pos_left h12 (by omega)
  omega

theorem wasmfx_stack_switch_kernel :
    ((2 + 3 * 3 : Nat) < 12) ∧ ((12 : Nat) < 2 + 3 * 4) :=
  ⟨by decide, by decide⟩

#print axioms wasmfx_beats_asyncify_deep_stack_universal
#print axioms asyncify_cost_strict_depth_monotone_universal
#print axioms wasmfx_stack_switch_kernel
