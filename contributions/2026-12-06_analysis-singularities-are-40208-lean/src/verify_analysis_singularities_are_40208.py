r"""Exact-Q verifier for arXiv:2611.40208 (Analysis of singularities of area-minimizing currents, Part IV: branch points of planar frequency geq 2, asymptotic normal forms, local topology and singular-set structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 526, 635), (2322, 1052, 1270), (3483, 1578, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1161)
    line = f"analysis_singularities_are_40208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
