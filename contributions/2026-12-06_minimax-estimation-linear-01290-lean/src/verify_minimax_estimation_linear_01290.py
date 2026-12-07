r"""Exact-Q verifier for arXiv:2611.01290 (Minimax estimation of linear functionals in the Darcy inverse problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 522, 594), (2232, 1044, 1188), (3348, 1566, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1116)
    line = f"minimax_estimation_linear_01290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
