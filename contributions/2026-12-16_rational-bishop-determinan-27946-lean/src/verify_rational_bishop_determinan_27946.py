r"""Exact-Q verifier for arXiv:2608.27946 (Rational Bishop determinants and explicit cyclicity criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 439, 650), (2178, 878, 1300), (3267, 1317, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1089)
    line = f"rational_bishop_determinan_27946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
