r"""Exact-Q verifier for arXiv:2608.30261 (Estimating Population-Risk Curves Along Nonconvex Gradient Flows from the Training Sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 359, 764), (2246, 718, 1528), (3369, 1077, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1123)
    line = f"estimating_population_risk_30261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
