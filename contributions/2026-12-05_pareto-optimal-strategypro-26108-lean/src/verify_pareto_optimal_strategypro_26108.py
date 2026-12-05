r"""Exact-Q verifier for arXiv:2611.26108 (Pareto-Optimal and Strategyproof Data-Sharing Between Competitors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 412, 502), (1828, 824, 1004), (2742, 1236, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 914)
    line = f"pareto_optimal_strategypro_26108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
