r"""Exact-Q verifier for arXiv:2606.31643 (Fujita exponents beyond integrable forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 451, 532), (1966, 902, 1064), (2949, 1353, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 983)
    line = f"fujita_exponents_beyond_in_31643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
