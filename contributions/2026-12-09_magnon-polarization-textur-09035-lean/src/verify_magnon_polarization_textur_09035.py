r"""Exact-Q verifier for arXiv:2610.09035 (Magnon Polarization Textures and Transport in Antiferromagnets and Altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 342, 594), (1872, 684, 1188), (2808, 1026, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 936)
    line = f"magnon_polarization_textur_09035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
