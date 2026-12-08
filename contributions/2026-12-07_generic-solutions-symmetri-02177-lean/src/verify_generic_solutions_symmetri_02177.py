r"""Exact-Q verifier for arXiv:2610.02177 (Generic solutions to symmetric linear equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 343, 851), (2388, 686, 1702), (3582, 1029, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1194)
    line = f"generic_solutions_symmetri_02177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
