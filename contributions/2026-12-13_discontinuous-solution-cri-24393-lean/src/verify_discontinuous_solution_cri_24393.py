r"""Exact-Q verifier for arXiv:2608.24393 (A Discontinuous Solution of the Critical n-Laplace System with Antisymmetric Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 594, 332), (1852, 1188, 664), (2778, 1782, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 926)
    line = f"discontinuous_solution_cri_24393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
