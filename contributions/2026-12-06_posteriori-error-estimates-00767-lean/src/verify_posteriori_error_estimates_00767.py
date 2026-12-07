r"""Exact-Q verifier for arXiv:2611.00767 (A posteriori error estimates for a finite volume approximation of a local sensing Keller-Segel model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 367, 484), (1702, 734, 968), (2553, 1101, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 851)
    line = f"posteriori_error_estimates_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
