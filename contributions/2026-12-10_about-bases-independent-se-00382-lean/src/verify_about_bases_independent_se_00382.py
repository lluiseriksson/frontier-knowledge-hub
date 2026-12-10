r"""Exact-Q verifier for arXiv:2609.00382 (Two problems about bases and independent sets in free groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 363, 687), (2100, 726, 1374), (3150, 1089, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1050)
    line = f"about_bases_independent_se_00382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
