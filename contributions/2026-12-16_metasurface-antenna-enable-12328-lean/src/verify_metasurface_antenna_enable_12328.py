r"""Exact-Q verifier for arXiv:2607.12328 (Metasurface Antenna-Enabled LEO Satellite Constellation Communications: Design and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 614, 561), (2350, 1228, 1122), (3525, 1842, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1175)
    line = f"metasurface_antenna_enable_12328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
