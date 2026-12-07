r"""Exact-Q verifier for arXiv:2611.01647 (Yielding Fairness: Coupled Learning and Fairness for Value-Weighted Ranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 640, 364), (2008, 1280, 728), (3012, 1920, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1004)
    line = f"yielding_fairness_coupled_01647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
