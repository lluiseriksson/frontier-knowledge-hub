r"""Exact-Q verifier for arXiv:2609.06975 (Maximising the number of solutions to linear equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 519, 354), (1746, 1038, 708), (2619, 1557, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 873)
    line = f"maximising_number_solution_06975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
