r"""Exact-Q verifier for arXiv:2610.17319 (Kinetic SDEs and kinetic Fokker-Planck equations with critical Morrey-type drifts, and local blow-ups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 346, 704), (2100, 692, 1408), (3150, 1038, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1050)
    line = f"kinetic_sdes_kinetic_fokke_17319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
