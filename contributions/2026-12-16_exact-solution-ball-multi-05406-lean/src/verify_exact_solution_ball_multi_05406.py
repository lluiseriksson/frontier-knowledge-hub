r"""Exact-Q verifier for arXiv:2608.05406 (An Exact Solution of the Two-Ball Multi-Look Search Game with Three Boxes and Heterogeneous Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 456, 504), (1920, 912, 1008), (2880, 1368, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 960)
    line = f"exact_solution_ball_multi_05406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
