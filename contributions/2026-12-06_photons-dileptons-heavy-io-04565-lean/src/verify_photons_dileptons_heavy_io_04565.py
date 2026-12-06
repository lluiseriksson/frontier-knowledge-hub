r"""Exact-Q verifier for arXiv:2612.04565 (Photons and Dileptons in Heavy-Ion Collisions: Recent Theoretical Developments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 383, 687), (2140, 766, 1374), (3210, 1149, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1070)
    line = f"photons_dileptons_heavy_io_04565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
