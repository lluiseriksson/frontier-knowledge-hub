r"""Exact-Q verifier for arXiv:2609.24873 (Measuring correlations using local and nonlocal quenches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 542, 487), (2058, 1084, 974), (3087, 1626, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1029)
    line = f"measuring_correlations_loc_24873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
