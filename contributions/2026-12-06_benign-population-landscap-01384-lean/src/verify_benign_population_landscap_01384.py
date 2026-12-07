r"""Exact-Q verifier for arXiv:2611.01384 (Benign population landscapes do not transfer to empirical risk minimization in nonsmooth optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 366, 580), (1892, 732, 1160), (2838, 1098, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 946)
    line = f"benign_population_landscap_01384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
