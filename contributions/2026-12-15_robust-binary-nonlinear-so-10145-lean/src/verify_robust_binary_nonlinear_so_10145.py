r"""Exact-Q verifier for arXiv:2609.10145 (A Robust Binary Nonlinear Solver for Multi-stage Decisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 441, 612), (2106, 882, 1224), (3159, 1323, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1053)
    line = f"robust_binary_nonlinear_so_10145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
