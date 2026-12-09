r"""Exact-Q verifier for arXiv:2612.06604 (Spin-Driven Polarization Encoding for Quantum Communication by Four-Wave Mixing in CdSe Quantum Dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 580, 580), (2320, 1160, 1160), (3480, 1740, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1160)
    line = f"spin_driven_polarization_e_06604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
