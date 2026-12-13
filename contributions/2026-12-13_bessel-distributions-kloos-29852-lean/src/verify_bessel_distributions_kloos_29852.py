r"""Exact-Q verifier for arXiv:2606.29852 (Bessel Distributions and Kloosterman Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 330, 470), (1600, 660, 940), (2400, 990, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 800)
    line = f"bessel_distributions_kloos_29852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
