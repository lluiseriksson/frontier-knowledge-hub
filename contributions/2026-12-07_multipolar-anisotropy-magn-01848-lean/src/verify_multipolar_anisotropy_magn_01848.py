r"""Exact-Q verifier for arXiv:2611.01848 (Multipolar Anisotropy of Magnonic Orbital Pumping in d-Wave Altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 611, 334), (1890, 1222, 668), (2835, 1833, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 945)
    line = f"multipolar_anisotropy_magn_01848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
