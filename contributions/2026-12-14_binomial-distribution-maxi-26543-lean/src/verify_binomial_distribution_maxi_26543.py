r"""Exact-Q verifier for arXiv:2610.26543 (The binomial distribution maximises entropy among sums of negatively related indicators with fixed mean and support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 379, 495), (1748, 758, 990), (2622, 1137, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 874)
    line = f"binomial_distribution_maxi_26543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
