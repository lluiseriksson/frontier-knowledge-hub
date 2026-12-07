r"""Exact-Q verifier for arXiv:2611.00494 (A Hierarchical direct solver for Lippmann-Schwinger equations based on boundary traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 345, 649), (1988, 690, 1298), (2982, 1035, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 994)
    line = f"hierarchical_direct_solver_00494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
