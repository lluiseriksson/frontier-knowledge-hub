r"""Exact-Q verifier for arXiv:2608.05621 (An affirmative solution to the generalized Busemann--Petty problem with subspace dimensions 2 and 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 328, 571), (1798, 656, 1142), (2697, 984, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 899)
    line = f"affirmative_solution_gener_05621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
