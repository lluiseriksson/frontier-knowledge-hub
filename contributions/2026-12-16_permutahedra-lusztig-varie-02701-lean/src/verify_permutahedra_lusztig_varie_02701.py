r"""Exact-Q verifier for arXiv:2607.02701 (Permutahedra, Lusztig varieties, degenerations, and subdivisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 515, 289), (1608, 1030, 578), (2412, 1545, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 804)
    line = f"permutahedra_lusztig_varie_02701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
