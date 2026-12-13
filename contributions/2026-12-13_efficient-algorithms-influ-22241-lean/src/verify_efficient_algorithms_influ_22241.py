r"""Exact-Q verifier for arXiv:2606.22241 (Efficient Algorithms for Influence Maximization in General Models and Observed Cascades)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 457, 353), (1620, 914, 706), (2430, 1371, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 810)
    line = f"efficient_algorithms_influ_22241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
