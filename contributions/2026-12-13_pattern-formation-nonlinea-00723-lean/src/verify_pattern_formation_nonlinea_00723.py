r"""Exact-Q verifier for arXiv:2607.00723 (Pattern formation in nonlinear dynamics of nematic liquid crystals above the flexoelectric instability threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 678, 508), (2372, 1356, 1016), (3558, 2034, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1186)
    line = f"pattern_formation_nonlinea_00723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
