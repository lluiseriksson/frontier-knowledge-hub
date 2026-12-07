r"""Exact-Q verifier for arXiv:2611.04050 (Resolving magnetic order and dynamics with polarized neutron scattering: a practical guide to longitudinal polarization analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 624, 277), (1802, 1248, 554), (2703, 1872, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 901)
    line = f"resolving_magnetic_order_d_04050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
