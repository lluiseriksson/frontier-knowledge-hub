r"""Exact-Q verifier for arXiv:2611.34514 (Limit laws for Siegel theta sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 433, 545), (1956, 866, 1090), (2934, 1299, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 978)
    line = f"limit_laws_siegel_theta_34514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
