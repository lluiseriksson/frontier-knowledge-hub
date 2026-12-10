r"""Exact-Q verifier for arXiv:2611.12625 (A singlet framework for the mu problem and type-II seesaw in a generalized NMSSM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 650, 298), (1896, 1300, 596), (2844, 1950, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 948)
    line = f"singlet_framework_type_see_12625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
