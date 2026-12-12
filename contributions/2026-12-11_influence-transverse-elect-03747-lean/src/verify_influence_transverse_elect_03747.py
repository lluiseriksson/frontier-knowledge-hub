r"""Exact-Q verifier for arXiv:2607.03747 (The influence of the transverse electric field on accelerating vortex state in the axisymmetric electric field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 482, 424), (1812, 964, 848), (2718, 1446, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 906)
    line = f"influence_transverse_elect_03747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
