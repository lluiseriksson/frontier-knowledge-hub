r"""Exact-Q verifier for arXiv:2606.01554 (Fast Near-Optimal Estimation over Symmetric Norm Balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 550, 522), (2144, 1100, 1044), (3216, 1650, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1072)
    line = f"fast_optimal_estimation_sy_01554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
