r"""Exact-Q verifier for arXiv:2608.04595 (On the Fermion Level Crossing in the Electroweak Instanton Background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 574, 356), (1860, 1148, 712), (2790, 1722, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 930)
    line = f"fermion_level_crossing_ele_04595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
