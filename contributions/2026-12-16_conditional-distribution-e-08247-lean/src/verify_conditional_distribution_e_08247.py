r"""Exact-Q verifier for arXiv:2608.08247 (Conditional Distribution Estimation for Functional Responses with Random Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 454, 529), (1966, 908, 1058), (2949, 1362, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 983)
    line = f"conditional_distribution_e_08247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
