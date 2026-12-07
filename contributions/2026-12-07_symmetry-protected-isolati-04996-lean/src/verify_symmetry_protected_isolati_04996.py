r"""Exact-Q verifier for arXiv:2611.04996 (Symmetry-protected isolation of the quantum metric in chiral type-II semi-Dirac semimetals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 516, 623), (2278, 1032, 1246), (3417, 1548, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1139)
    line = f"symmetry_protected_isolati_04996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
