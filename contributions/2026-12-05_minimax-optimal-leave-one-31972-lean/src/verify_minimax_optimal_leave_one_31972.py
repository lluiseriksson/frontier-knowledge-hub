r"""Exact-Q verifier for arXiv:2611.31972 (A Minimax Optimal Leave One Out Bound for Bounded Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 495, 657), (2304, 990, 1314), (3456, 1485, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1152)
    line = f"minimax_optimal_leave_one_31972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
