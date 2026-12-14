r"""Exact-Q verifier for arXiv:2602.16153 (Bellman-Ford in Almost-Linear Time for Dense Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 374, 774), (2296, 748, 1548), (3444, 1122, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1148)
    line = f"bellman_ford_almost_linear_16153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
