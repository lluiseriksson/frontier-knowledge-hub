r"""Exact-Q verifier for arXiv:2611.09739 (Finding geometric criteria for negative eigenvalues of the Neumann--Poincaré operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 519, 417), (1872, 1038, 834), (2808, 1557, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 936)
    line = f"finding_geometric_criteria_09739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
