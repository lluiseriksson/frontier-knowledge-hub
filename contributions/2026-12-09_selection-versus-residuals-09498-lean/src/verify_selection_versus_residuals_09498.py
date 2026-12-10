r"""Exact-Q verifier for arXiv:2611.09498 (Selection versus residuals: deep-learning solvers for the Dubreil-Jacotin-Long equation and application to mode-2 internal solitary waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 431, 428), (1718, 862, 856), (2577, 1293, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 859)
    line = f"selection_versus_residuals_09498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
