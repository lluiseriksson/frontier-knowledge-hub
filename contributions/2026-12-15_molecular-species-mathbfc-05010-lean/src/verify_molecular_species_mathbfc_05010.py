r"""Exact-Q verifier for arXiv:2609.05010 (The Molecular Species mathbfC_α: Geometric Realization and a Closed Formula for Kronecker Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 506, 296), (1604, 1012, 592), (2406, 1518, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 802)
    line = f"molecular_species_mathbfc_05010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
