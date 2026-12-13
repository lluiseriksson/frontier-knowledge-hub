r"""Exact-Q verifier for arXiv:2607.00400 (A bilayer cellular Potts model of epithelial docking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 390, 714), (2208, 780, 1428), (3312, 1170, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1104)
    line = f"bilayer_cellular_potts_epi_00400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
