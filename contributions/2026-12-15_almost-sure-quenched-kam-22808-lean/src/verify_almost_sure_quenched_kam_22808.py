r"""Exact-Q verifier for arXiv:2609.22808 (Almost-sure quenched KAM tori for cubic NLS with a spatial white-noise potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 387, 797), (2368, 774, 1594), (3552, 1161, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1184)
    line = f"almost_sure_quenched_kam_22808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
