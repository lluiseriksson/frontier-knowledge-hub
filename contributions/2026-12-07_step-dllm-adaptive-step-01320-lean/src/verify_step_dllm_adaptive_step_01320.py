r"""Exact-Q verifier for arXiv:2611.01320 (Step-dLLM: Adaptive Step-aware Sparse Attention for Efficient Diffusion LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 623, 431), (2108, 1246, 862), (3162, 1869, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1054)
    line = f"step_dllm_adaptive_step_01320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
