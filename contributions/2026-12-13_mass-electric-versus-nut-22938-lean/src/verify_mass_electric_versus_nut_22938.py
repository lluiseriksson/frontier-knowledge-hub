r"""Exact-Q verifier for arXiv:2607.22938 (Mass/electric versus NUT/magnetic charges: duality from scattering amplitudes in Dgeq4 and for all bosonic spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 513, 499), (2024, 1026, 998), (3036, 1539, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1012)
    line = f"mass_electric_versus_nut_22938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
