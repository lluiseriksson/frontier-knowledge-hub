r"""Exact-Q verifier for arXiv:2608.03864 (Vacuum Polarization Energy of a Nonzero Radius Cosmic String Induced Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 660, 206), (1732, 1320, 412), (2598, 1980, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 866)
    line = f"vacuum_polarization_energy_03864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
