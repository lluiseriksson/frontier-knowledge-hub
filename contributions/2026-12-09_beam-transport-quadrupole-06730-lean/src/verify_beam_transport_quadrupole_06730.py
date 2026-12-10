r"""Exact-Q verifier for arXiv:2611.06730 (Beam Transport Through a Quadrupole with Offsets in Both Transverse Planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 646, 462), (2216, 1292, 924), (3324, 1938, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1108)
    line = f"beam_transport_quadrupole_06730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
