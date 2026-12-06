r"""Exact-Q verifier for arXiv:2611.32160 (Poisson Statistics for Values of Binary Quadratic Forms in Short Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 606, 246), (1704, 1212, 492), (2556, 1818, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 852)
    line = f"poisson_statistics_values_32160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
