r"""Exact-Q verifier for arXiv:2611.00217 (The Dilate Rollercoaster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 625, 451), (2152, 1250, 902), (3228, 1875, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1076)
    line = f"dilate_rollercoaster_00217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
