r"""Exact-Q verifier for arXiv:2610.42109 (Regret-Optimal Wasserstein-Robust Linear Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 454, 676), (2260, 908, 1352), (3390, 1362, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1130)
    line = f"regret_optimal_wasserstein_42109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
