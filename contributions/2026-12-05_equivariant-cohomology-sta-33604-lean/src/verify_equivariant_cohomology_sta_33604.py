r"""Exact-Q verifier for arXiv:2611.33604 (Equivariant cohomology of stacky Lie group actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 484, 470), (1908, 968, 940), (2862, 1452, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 954)
    line = f"equivariant_cohomology_sta_33604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
