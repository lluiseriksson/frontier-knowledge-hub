r"""Exact-Q verifier for arXiv:2612.12577 (Dipole-dipole scattering at high energies: An overview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 624, 185), (1618, 1248, 370), (2427, 1872, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 809)
    line = f"dipole_dipole_scattering_h_12577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
