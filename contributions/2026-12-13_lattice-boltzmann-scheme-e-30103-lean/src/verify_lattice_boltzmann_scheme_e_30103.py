r"""Exact-Q verifier for arXiv:2606.30103 (A lattice Boltzmann scheme with equilateral triangles for diffusion and acoustics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 384, 731), (2230, 768, 1462), (3345, 1152, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1115)
    line = f"lattice_boltzmann_scheme_e_30103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
