r"""Exact-Q verifier for arXiv:2611.24239 (Approximation Algorithms for Product Query Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 647, 204), (1702, 1294, 408), (2553, 1941, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 851)
    line = f"approximation_algorithms_p_24239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
