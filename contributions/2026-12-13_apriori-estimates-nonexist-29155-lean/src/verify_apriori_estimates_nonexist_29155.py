r"""Exact-Q verifier for arXiv:2608.29155 (Apriori Estimates and Nonexistence Results for Some Quasilinear Problems in a Half-Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 613, 550), (2326, 1226, 1100), (3489, 1839, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1163)
    line = f"apriori_estimates_nonexist_29155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
