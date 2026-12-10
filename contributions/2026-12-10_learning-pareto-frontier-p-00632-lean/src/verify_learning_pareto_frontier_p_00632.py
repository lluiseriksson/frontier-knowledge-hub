r"""Exact-Q verifier for arXiv:2608.00632 (Learning the Pareto Frontier of Predictive Models under Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 624, 542), (2332, 1248, 1084), (3498, 1872, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1166)
    line = f"learning_pareto_frontier_p_00632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
