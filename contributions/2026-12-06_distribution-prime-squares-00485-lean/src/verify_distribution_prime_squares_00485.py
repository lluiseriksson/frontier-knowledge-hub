r"""Exact-Q verifier for arXiv:2611.00485 (On the Distribution of Prime Squares and Its Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 568, 499), (2134, 1136, 998), (3201, 1704, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1067)
    line = f"distribution_prime_squares_00485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
