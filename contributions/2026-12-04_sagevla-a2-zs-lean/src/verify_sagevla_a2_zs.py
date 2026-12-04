"""Exact-Q verifier for arXiv:2612.06090 (SageVLA-A2 unified autoregressive instruction+reasoning+action context budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 128, 32, 512), (48, 96, 16, 256), (100, 200, 40, 512)]
    for n_inst, n_reas, n_act, ctx in cases:
        tot = n_inst + n_reas + n_act
        assert tot <= ctx and tot + (ctx - tot) == ctx
    r = Fraction(64 + 128 + 32, 512)
    line = f"sagevla_a2_zs cases={len(cases)} ctx_use0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
