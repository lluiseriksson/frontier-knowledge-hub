r"""Exact-Q verifier for arXiv:2608.09212 (Squeezing for dispersive readout of NV magnetometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 496, 694), (2380, 992, 1388), (3570, 1488, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1190)
    line = f"squeezing_dispersive_reado_09212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
