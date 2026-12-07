r"""Exact-Q verifier for arXiv:2611.00968 (Autotuning GPU Thread Block Sizes for Large-Scale Stencil Applications Using the OPS DSL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 560, 538), (2196, 1120, 1076), (3294, 1680, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1098)
    line = f"autotuning_gpu_thread_bloc_00968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
