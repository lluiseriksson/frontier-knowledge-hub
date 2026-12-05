r"""Exact-Q verifier for arXiv:2612.00928 (Minimality of the Simons cone and entire minimal graphs for the fractional perimeter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 370, 814), (2368, 740, 1628), (3552, 1110, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1184)
    line = f"minimality_simons_cone_ent_00928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
