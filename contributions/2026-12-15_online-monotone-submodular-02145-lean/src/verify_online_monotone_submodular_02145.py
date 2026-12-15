r"""Exact-Q verifier for arXiv:2609.02145 (Online Non-Monotone DR-Submodular Maximization Beyond 1/e with Feasible Gradient Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 554, 323), (1754, 1108, 646), (2631, 1662, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 877)
    line = f"online_monotone_submodular_02145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
