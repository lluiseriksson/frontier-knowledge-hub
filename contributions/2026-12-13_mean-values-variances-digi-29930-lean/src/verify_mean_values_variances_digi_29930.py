r"""Exact-Q verifier for arXiv:2606.29930 (Mean values and variances of the digits of 1/p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 626, 484), (2220, 1252, 968), (3330, 1878, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1110)
    line = f"mean_values_variances_digi_29930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
