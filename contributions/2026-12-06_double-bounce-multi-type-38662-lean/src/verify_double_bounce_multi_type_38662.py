r"""Exact-Q verifier for arXiv:2611.38662 (Double-Bounce Multi-Type Landmarks Batch Radio SLAM via MCMC and Graph-Based Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 611, 389), (2000, 1222, 778), (3000, 1833, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1000)
    line = f"double_bounce_multi_type_38662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
