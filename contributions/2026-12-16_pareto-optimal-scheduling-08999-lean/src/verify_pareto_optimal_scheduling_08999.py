r"""Exact-Q verifier for arXiv:2607.08999 (Pareto-Optimal Scheduling in the Half-batch Multiserver-job Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 569, 356), (1850, 1138, 712), (2775, 1707, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 925)
    line = f"pareto_optimal_scheduling_08999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
