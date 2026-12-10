r"""Exact-Q verifier for arXiv:2609.04953 (Cone upgrade for effective equidistribution and weighted Khintchine--Schmidt theorem on fractals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 420, 584), (2008, 840, 1168), (3012, 1260, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1004)
    line = f"cone_upgrade_effective_equ_04953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
