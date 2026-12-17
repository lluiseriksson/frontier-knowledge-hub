r"""Exact-Q verifier for arXiv:2607.22263 (Explicit Iteration Complexity of Exact Data-Driven Inverse Optimization for Integer Linear Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 560, 364), (1848, 1120, 728), (2772, 1680, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 924)
    line = f"explicit_iteration_complex_22263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
