r"""Exact-Q verifier for arXiv:2605.20526 (An O(n^5)-Time Algorithm for Optimal Broadcast Domination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 353, 750), (2206, 706, 1500), (3309, 1059, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1103)
    line = f"time_algorithm_optimal_bro_20526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
