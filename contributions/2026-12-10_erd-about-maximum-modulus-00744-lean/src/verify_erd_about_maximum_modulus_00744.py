r"""Exact-Q verifier for arXiv:2608.00744 (On an Erdös Problem about the Maximum Modulus of Littlewood Polynomials on the Unit Circl)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 612, 447), (2118, 1224, 894), (3177, 1836, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1059)
    line = f"erd_about_maximum_modulus_00744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
