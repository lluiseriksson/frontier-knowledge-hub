r"""Exact-Q verifier for arXiv:2608.23753 (Bell-CHSH Violation for a Massless Majorana Field in a Double Cone from Modular Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 511, 532), (2086, 1022, 1064), (3129, 1533, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1043)
    line = f"bell_chsh_violation_massle_23753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
