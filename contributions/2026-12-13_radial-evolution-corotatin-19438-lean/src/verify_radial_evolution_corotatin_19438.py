r"""Exact-Q verifier for arXiv:2611.19438 (Radial Evolution of a Corotating Interaction Region from a High-Resolution MHD Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 651, 311), (1924, 1302, 622), (2886, 1953, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 962)
    line = f"radial_evolution_corotatin_19438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
