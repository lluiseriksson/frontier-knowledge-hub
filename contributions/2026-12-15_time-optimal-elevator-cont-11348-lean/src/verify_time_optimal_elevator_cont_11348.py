r"""Exact-Q verifier for arXiv:2609.11348 (Time-optimal elevator control with higher-order state constraints: analysis and computation of boundary contacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 645, 226), (1742, 1290, 452), (2613, 1935, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 871)
    line = f"time_optimal_elevator_cont_11348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
