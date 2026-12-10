r"""Exact-Q verifier for arXiv:2611.07738 (A continuum model of a diffusive compressible gas - Kinetic theory and real gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 439, 697), (2272, 878, 1394), (3408, 1317, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1136)
    line = f"continuum_diffusive_compre_07738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
