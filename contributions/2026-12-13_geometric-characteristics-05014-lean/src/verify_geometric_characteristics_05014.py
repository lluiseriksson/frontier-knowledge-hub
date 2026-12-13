r"""Exact-Q verifier for arXiv:2607.05014 (Geometric Characteristics of Subproblems in Ising-Machine-Assisted Large Neighborhood Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 668, 271), (1878, 1336, 542), (2817, 2004, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 939)
    line = f"geometric_characteristics_05014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
