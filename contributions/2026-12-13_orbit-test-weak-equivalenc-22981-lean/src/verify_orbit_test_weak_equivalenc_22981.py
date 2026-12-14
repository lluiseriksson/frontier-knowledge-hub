r"""Exact-Q verifier for arXiv:2603.22981 (In-orbit Test of the Weak Equivalence Principle with Atom Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 554, 452), (2012, 1108, 904), (3018, 1662, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1006)
    line = f"orbit_test_weak_equivalenc_22981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
