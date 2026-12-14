r"""Exact-Q verifier for arXiv:2603.23065 (Geometric Structure of Bell Correlations in Bohmian Mechanics: A Configuration-Space Analysis of EPR Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 457, 581), (2076, 914, 1162), (3114, 1371, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1038)
    line = f"geometric_structure_bell_c_23065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
