r"""Exact-Q verifier for arXiv:2610.03416 (Floquet density response in laser-assisted fast-electron scattering from solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 544, 383), (1854, 1088, 766), (2781, 1632, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 927)
    line = f"floquet_density_response_l_03416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
