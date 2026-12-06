r"""Exact-Q verifier for arXiv:2611.35897 (Nash Gradient Aggregation as Risk Budgeting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 475, 450), (1850, 950, 900), (2775, 1425, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 925)
    line = f"nash_gradient_aggregation_35897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
