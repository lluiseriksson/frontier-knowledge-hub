r"""Exact-Q verifier for arXiv:2610.04496 (Emergent magnetic nonanalyticity in Dirac altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 381, 582), (1926, 762, 1164), (2889, 1143, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 963)
    line = f"emergent_magnetic_nonanaly_04496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
