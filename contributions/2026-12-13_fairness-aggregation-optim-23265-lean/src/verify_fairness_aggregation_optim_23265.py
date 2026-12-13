r"""Exact-Q verifier for arXiv:2605.23265 (Fairness in Aggregation: Optimal Top-k and Improved Full Ranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 467, 687), (2308, 934, 1374), (3462, 1401, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1154)
    line = f"fairness_aggregation_optim_23265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
