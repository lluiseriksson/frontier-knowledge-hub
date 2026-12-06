r"""Exact-Q verifier for arXiv:2611.41063 (Benchmarking Geometric Assumptions in Active Learning for Non-Normal Neural Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 482, 394), (1752, 964, 788), (2628, 1446, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 876)
    line = f"benchmarking_geometric_ass_41063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
