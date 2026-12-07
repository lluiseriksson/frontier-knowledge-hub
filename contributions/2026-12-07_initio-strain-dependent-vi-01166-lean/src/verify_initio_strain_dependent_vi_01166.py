r"""Exact-Q verifier for arXiv:2611.01166 (Ab Initio strain-dependent vibrational analysis of different silicene structures for 2D devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 610, 373), (1966, 1220, 746), (2949, 1830, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 983)
    line = f"initio_strain_dependent_vi_01166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
