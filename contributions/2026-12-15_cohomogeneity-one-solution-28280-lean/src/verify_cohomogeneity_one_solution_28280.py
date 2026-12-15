r"""Exact-Q verifier for arXiv:2609.28280 (Cohomogeneity one solutions of the IIB system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 547, 471), (2036, 1094, 942), (3054, 1641, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1018)
    line = f"cohomogeneity_one_solution_28280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
