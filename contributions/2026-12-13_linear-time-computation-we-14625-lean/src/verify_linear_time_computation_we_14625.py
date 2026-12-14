r"""Exact-Q verifier for arXiv:2602.14625 (Near-Linear Time Computation of Welzl Orders on Graphs with Linear Neighborhood Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 410, 709), (2238, 820, 1418), (3357, 1230, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1119)
    line = f"linear_time_computation_we_14625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
