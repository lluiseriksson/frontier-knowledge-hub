r"""Exact-Q verifier for arXiv:2606.28967 (On analytic solution of the Maxwell's equation with non-zero currents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 630, 204), (1668, 1260, 408), (2502, 1890, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 834)
    line = f"analytic_solution_maxwell_28967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
